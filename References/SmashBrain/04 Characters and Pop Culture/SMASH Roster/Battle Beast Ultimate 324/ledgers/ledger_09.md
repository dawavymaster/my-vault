---
title: "Battle Beast Ultimate 324 — Ledger 09 (Roblox engine reference for the features the cut calls)"
tags: [battle-beast, ultimate, cutscene, phase-b, ledger, update-324]
date: 2026-10-24
status: phase-b-ledger
implementation: false
---

# Ledger 09 — Roblox engine reference (batch B09)

Related: [00 Master brief](../00%20Master%20brief.md) · [01 Chapter plan](../01%20Chapter%20plan.md) · [02 Note ledger plan](../02%20Note%20ledger%20plan.md) · [batch list](../ledger_batches/batch_09.txt)

One entry per path in `ledger_batches/batch_09.txt` (386 paths, all present on disk under their listed names; none needed resolving), in batch order, grouped by folder. Fields, verdicts and reason codes follow the ledger plan §2. No 323 ledger covers these paths. For every page I read the title, summary and member description; I opened the full page (or the full class section) for every member the 324 modules call, as named in C4 (§1, §2, §3, §8, §9.1, §9.4), C5 (§1.3, §1.4, §4) and C7 (§1.2, §5.3–5.5, F6), and used C8's QA ids (including QA-VFX-08/09, QA-CAM-11, QA-NET-01, QA-DMG-01, QA-PERF-01). Read before writing: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, the master brief §8–10, the chapter plan, the ledger plan. No Studio calls, no web, no media: no entry claims viewing frames, and every engine fact is the imported reference's own claim, not a runtime test. "G1" is the brief's first build slice (sun gate, scale, clearance). "Proposal for Cn" marks a change no chapter has made; reconciliation decides (brief §11.4).

Module names: `BeastFX324`, `BeastStage324`, `BeastDirector324`, `BeastChoreography324`, `CinemaCues264.Q.Beast324` (played by the unchanged `CinemaAudio264`), plus `UltimateClient101`, `UltimateService101` and the harness `QA324` where an engine call lives outside the four new modules.

**Counts (386 entries):** APPLIED 93 · CONSTRAINT 26 · REFERENCE 17 · SUPERSEDED 0 · NOT-APPLICABLE 250 (NA-API 171, NA-DUPLICATE 79).

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects

### L09-0001 · global, FX-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Code Examples\Subjects\06 VFX lighting and surface appearance.md`
- **Gist:** Subject router for beams, particle bursts, sky and light fragments; insists on naming each carrier and testing side, rear and background views.
- **Verdict:** REFERENCE
- **Applies to:** C4; BeastFX324; QA-VIS-02
- **How:** Informs C4's one-carrier-per-row design: every FX row names its carrier and space (A, contact, body, sky). Its side/rear test rule is what QA-VIS-02's shot-camera plus side-camera stills at K-05/K-06 do; no fragment code is copied.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs

### L09-0002 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\creator-programs\spotlights.md`
- **Gist:** Creator Spotlights is a DevForum article programme for creators; it matched the batch only on the word "spotlights".
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — a community programme page, not an engine feature.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-mansion-of-wonder

### L09-0003 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\education\build-it-play-it-mansion-of-wonder\making-an-explosion.md`
- **Gist:** Education tutorial recolouring and retexturing a stock explosion particle in a sample place.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — beginner tutorial; FX-BOOM is built from C4's PRESETS, no Explosion instance or tutorial asset is used.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\effects

### L09-0004 · FX-SUN
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\effects\beams.md`
- **Gist:** Guide to Beam texture, colour, transparency, width, texture length and mode, facing and curve between two attachments.
- **Verdict:** REFERENCE
- **Applies to:** FX-SUN; BeastFX324; C4 §2.4
- **How:** Defines the FX-SUN fallback if particles at D = 300 fail G1: one FaceCamera Beam per layer, two carrier attachments 2·size apart along the camera's up axis, TextureMode Stretch, TextureLength 1, no curve. Same textures and colours as the particle layers.
- **Check:** QA-CAM-10, QA-VFX-01

### L09-0005 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\effects\highlighting.md`
- **Gist:** Guide to Highlight outlines and fills, depth modes and the per-client instance limit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight is created; C4 §1.1 allows no outline or fill glow on actors (owner: characters must not glow).
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\environment

### L09-0006 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\environment\atmosphere.md`
- **Gist:** Guide to Atmosphere density, offset, haze, colour, glare and decay, with a red-decay sunset example.
- **Verdict:** REFERENCE
- **Applies to:** BeastStage324; C4 §2.5; QA-VFX-07
- **How:** Its sunset recipe is the model for BeastAir324, but the example's red Decay (255, 90, 80) is replaced by 184, 120, 76 (hue 24°) so no colour reads as red; Haze 2.0 and Glare 0.25 keep the colosseum at 120 studs readable.
- **Check:** QA-VFX-07, QA-VIS-01

### L09-0007 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\environment\lighting.md`
- **Gist:** Guide to global Lighting in five groups: colour, intensity, shadows, appearance and environment.
- **Verdict:** REFERENCE
- **Applies to:** BeastStage324; C4 §3.1; QA-LIF-02
- **How:** Maps onto the 14 SAVED properties: colour (Ambient, OutdoorAmbient, ColorShift), intensity (Brightness 2.3, ExposureCompensation 0), shadows (GlobalShadows, newly saved). Appearance properties (LightingStyle, ShadowSoftness) are left at the map's values.
- **Check:** QA-LIF-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes

### L09-0008 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Atmosphere.md`
- **Gist:** Atmosphere scatters sunlight through air particles; while one exists under Lighting, the fog properties are hidden.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; C4 §2.5, §3.1; QA-LIF-02
- **How:** With BeastAir324 applied, LOOK's FogStart 0 / FogEnd 100000 are inert; they are still saved and restored because the map may have no Atmosphere after restore. The map's Atmosphere is parked by reference so exactly one is active.
- **Check:** QA-LIF-02

### L09-0009 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AtmosphereSensor.md`
- **Gist:** AtmosphereSensor outputs air density and relative wind velocity at its position for aerodynamics.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no aerodynamic simulation; everything moves on authored τ tracks.
- **Check:** —

### L09-0010 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioEqualizer.md`
- **Gist:** AudioEqualizer is the wired new-audio-API three-band equaliser with movable crossovers.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — CinemaAudio264 plays legacy Sounds; R-D8 uses EqualizerSoundEffect (L09-0018).
- **Check:** —

### L09-0011 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\AudioReverb.md`
- **Gist:** AudioReverb is the wired new-audio-API reverb with decay, delay, density and filter controls.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the cut adds no reverb and CinemaAudio264 is unchanged (brief §9.1).
- **Check:** —

### L09-0012 · FX-SUN
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Beam.md`
- **Gist:** Beam draws a texture along a Bézier between two attachments; both must descend from Workspace; FaceCamera keeps it camera-facing.
- **Verdict:** APPLIED
- **Applies to:** FX-SUN; BeastFX324; C4 §2.4, §8.2; QA-VFX-05
- **How:** The FX-SUN fallback hangs both attachments on the sky carrier (a Workspace part) and sets FaceCamera = true so the stretched disc never turns edge-on. No ribbon or limb Beams in this cut (C4 §1.1). Teardown destroys them with the FX folder.
- **Check:** QA-CAM-10, QA-VFX-05

### L09-0013 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\BloomEffect.md`
- **Gist:** BloomEffect makes colours above a threshold glow; several BloomEffects compose; it works only enabled under Lighting or the camera.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324; C4 §3.7; QA-VFX-04, QA-VFX-06
- **How:** BeastBloom324 (0.25 / 24 / 1.4) adds to any bloom the map leaves enabled, so the effective threshold can drop. Proposal for C7: the director logs enabled map BloomEffects at new() and QA-VFX-06 runs with them present (open question 1).
- **Check:** QA-VFX-04, QA-VFX-06

### L09-0014 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\CacheableContentProvider.md`
- **Gist:** CacheableContentProvider is an internal caching base for engine content services.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not callable; preloading uses ContentProvider:PreloadAsync (L09-0168).
- **Check:** —

### L09-0015 · S01–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ColorCorrectionEffect.md`
- **Gist:** ColorCorrectionEffect adjusts brightness, contrast, saturation and tint; several instances stack.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324; C4 §3.5–3.6; QA-VFX-06
- **How:** BeastGrade324 stacks with any map grade, so its real-t keys (saturation +0.04 to +0.16, contrast +0.10 to +0.16) are deltas over the map's look. The flash bumps live on our instance only and leave with it.
- **Check:** QA-VFX-06, QA-LIF-02

### L09-0016 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ContentProvider.md`
- **Gist:** ContentProvider streams assets on first use, which can delay sounds and textures; it offers preloading and fetch status.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; CinemaCues264.Q.Beast324; AssetStreaming310; C5 R-D4; C7 §5
- **How:** First use would make the 0.05 sting and the first FX textures late. The director preloads cue ids, both VO ids and the 13 FX textures at module load (R-D4) and Beast324Assets when the folder arrives.
- **Check:** QA-AUD-04, QA-LIF-06

### L09-0017 · S01–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\DepthOfFieldEffect.md`
- **Gist:** DepthOfFieldEffect blurs near and far of a focus distance; works only enabled under Lighting or the current camera.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (BeastFocus324); C1; C4 §3.7
- **How:** The director creates BeastFocus324 and destroys it at restore; C1 keys focus per shot; C4 caps FarIntensity at 0.3 and NearIntensity at 0, and no contact witness is blurred on its contact frame.
- **Check:** QA-VIS-02, QA-LIF-02

### L09-0018 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\EqualizerSoundEffect.md`
- **Gist:** EqualizerSoundEffect sets gain on three fixed bands (below 400 Hz, 400–4000, above 4000) of the Sound or SoundGroup it is parented to.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; CinemaAudio264 group CinemaSfx264; C5 §4.5 (R-D8)
- **How:** R-D8 parents one equaliser directly under the CinemaSfx264 SoundGroup for 6.40–8.75, driving HighGain and MidGain from C.Rate(t). Parented to the folder alone it would do nothing; teardown removes it with the folder.
- **Check:** R-D8 probe (C5 §11.1), QA-LIF-03

### L09-0019 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Explosion.md`
- **Gist:** Explosion pushes parts in a radius, breaks joints and kills unshielded Humanoids; it has a stock visual.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — NOT used: no physics explosions; damage is one server event at 9.30 and every boom is non-mesh particles.
- **Check:** —

### L09-0020 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Highlight.md`
- **Gist:** Highlight draws an outline and interior overlay on an object, with depth modes and a 255-instance limit.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — NOT used: no actor outline or glow (owner rule; C4 §1.1).
- **Check:** —

### L09-0021 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\HSRDataContentProvider.md`
- **Gist:** HSRDataContentProvider is an internal service caching hidden-surface data for layered clothing.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — internal, not callable.
- **Check:** —

### L09-0022 · G1, global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Lighting.md`
- **Gist:** Lighting holds global light properties and returns the sun direction computed from ClockTime and GeographicLatitude.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; QA324 (G1); C4 §2.2–2.3, §9.4
- **How:** GetSunDirection (still valid below the horizon) is the G1 sun gate: sweep latitude and ClockTime, convert to A with yaw −33.69°, pass at ≤ 5° from Ŝ_A = (−0.891, 0.454, −0.023); planning values 15.9 / −61.3.
- **Check:** G1 sun gate, QA-LIF-02

### L09-0023 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\MeshContentProvider.md`
- **Gist:** MeshContentProvider is an internal service fetching and caching meshes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — internal, not callable.
- **Check:** —

### L09-0024 · B1, K-01
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Motor6D.md`
- **Gist:** Motor6D is an animatable joint, superseded by AnimationConstraint for avatar rigs when AvatarJointUpgrade is enabled.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324 (C.Bind, C.MaceOf); C7 F6, §2.9
- **How:** C.Bind finds MaceGrip135F as a JointInstance with Part0 Right Arm. Pack135F creates that Motor6D itself, so it survives, but G1 must confirm both doubles' body joints still resolve; else mace_missing selects the hidden mode.
- **Check:** QA-LIF-01

### L09-0025 · FX-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ParticleEmitter.md`
- **Gist:** ParticleEmitter emits 2D particles from an Attachment's position or a Part's shape, with motion, appearance and flipbook controls.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.1, §8.4, §9.1
- **How:** Attachment rows emit from the point, Sphere rows parent to the carrier Part. Page-only members used: Squash (−1.5 to −3 on sparks, grains and the roar sheet), EmissionDirection via face, ShapeInOut Outward; Brightness stays default.
- **Check:** QA-VFX-03, QA-VFX-09

### L09-0026 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\PointLight.md`
- **Gist:** PointLight lights spherically within Range and only as a direct child of a Workspace Part or Attachment.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (Light324); BeastFX324 (FX light); C4 §3.3–3.4
- **How:** Actor lights are Attachment + PointLight on each double's Torso; the FX light sits on its carrier. At most three, brightness ≤ 2, range ≤ 28 (engine clamp 120), Shadows false, moved only at brightness 0.
- **Check:** QA-VFX-04

### L09-0027 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\ReverbSoundEffect.md`
- **Gist:** ReverbSoundEffect simulates room echoes on a Sound or SoundGroup.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb is added; perspective changes are staged rows (C5 §3.2).
- **Check:** —

### L09-0028 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\RunService.md`
- **Gist:** RunService manages time and run context: render bindings, frame events and client, server and Studio checks.
- **Verdict:** APPLIED
- **Applies to:** UltimateClient101; UltimateService101; BeastDirector324; QA324; C7 §1.2
- **How:** Three uses: the client render binding that drives the director's _update (L09-0270), the server's Heartbeat damage at 9.30 (L09-0273) and IsStudio gating the QA summary (L09-0280).
- **Check:** QA-FPS-01, QA-DMG-01

### L09-0029 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SelectionHighlightManager.md`
- **Gist:** SelectionHighlightManager draws Studio selection outlines for the user and collaborators.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Studio-only service.
- **Check:** —

### L09-0030 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SlimContentProvider.md`
- **Gist:** SlimContentProvider fetches lightweight model representations for rendering.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — internal, not for experience scripts.
- **Check:** —

### L09-0031 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SolidModelContentProvider.md`
- **Gist:** SolidModelContentProvider is an internal content provider for solid models.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — internal, no developer function.
- **Check:** —

### L09-0032 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\Sound.md`
- **Gist:** Sound plays an audio asset, positional under a Part or Attachment, otherwise at constant level everywhere.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 with CinemaCues264.Q.Beast324; C5 §1.3
- **How:** All 324 sounds are 2D (in a SoundService folder), so roll-off and Doppler never apply; level is Volume, pitch and length PlaybackSpeed. One-shots die on Ended or after 12 s.
- **Check:** QA-AUD-01, QA-AUD-04

### L09-0033 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundEffect.md`
- **Gist:** SoundEffect is the base class of legacy audio effects; Priority orders several effects on one target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — at most one effect exists (R-D8), so ordering never matters.
- **Check:** —

### L09-0034 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundGroup.md`
- **Gist:** SoundGroup multiplies the volume of member Sounds and hosts shared effects.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 groups CinemaSfx264, CinemaVoice264; C5 §1.3, §10.2
- **How:** The only duck (sfx × 0.7 while a line plays, 14.65–17.73) is a group multiplier inside our folder; no other SoundGroup or player volume is touched.
- **Check:** QA-AUD-02, QA-LIF-02

### L09-0035 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SoundService.md`
- **Gist:** SoundService configures the audio engine and commonly stores SoundGroups and non-positional sounds.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 folder; C5 §1.3
- **How:** The audio folder lives in SoundService, so the cut is 2D and heard only by the client that built it: participants hear it, a bystander creates nothing.
- **Check:** QA-NET-01, QA-LIF-03

### L09-0036 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SpotLight.md`
- **Gist:** SpotLight emits a cone of light set by Range, Angle and Face.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C4 §1.1 permits PointLights only.
- **Check:** —

### L09-0037 · S02, S04, FX-SUN
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\classes\SunRaysEffect.md`
- **Gist:** SunRaysEffect draws a halo around the sun shaped by occluders; it may not render on low-end devices.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; C4 §2.5
- **How:** We add none and keep CinemaRays132 at its own 0.05. With CelestialBodiesShown false it may not render at all (a G1 fact to record); FX-SUN carries the glare either way.
- **Check:** G1 log, QA-VIS-01

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums

### L09-0038 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ExplosionType.md`
- **Gist:** ExplosionType enum chooses whether an Explosion craters Terrain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion, no Terrain; craters are the 281 crater props (C4 §5.5).
- **Check:** —

### L09-0039 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\HighlightDepthMode.md`
- **Gist:** HighlightDepthMode enum: AlwaysOnTop or Occluded.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0040 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\LightingStyle.md`
- **Gist:** LightingStyle enum: Realistic or Soft lighting intent.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — LightingStyle is not written or saved; the map's style stands and the QA-VIS stills record it.
- **Check:** —

### L09-0041 · FX-LAUNCH, FX-CLASH, FX-ROAR
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShape.md`
- **Gist:** ParticleEmitterShape enum lists Box, Sphere, Cylinder and Disc emission volumes.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 shape field; C4 §8.4, §9.1
- **How:** Sphere for the boom dome shell (emitter on the carrier Part), Disc for the K-05 fans across planeNormal, Box for the roar sheet; Cylinder unused.
- **Check:** QA-VFX-08

### L09-0042 · FX-*
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShapeInOut.md`
- **Gist:** ParticleEmitterShapeInOut enum: emit outward, inward or both from the shape surface.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** Every shaped row uses Outward; Inward is not used because the gather phase is body wakes, not inward suction.
- **Check:** QA-VIS-02

### L09-0043 · FX-BOOM, FX-ROAR
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleEmitterShapeStyle.md`
- **Gist:** ParticleEmitterShapeStyle enum: emit from the volume or only the surface of the shape.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** Surface for the dome shell and disc fans (a crisp shell), Volume for the roar box.
- **Check:** QA-VIS-02

### L09-0044 · FX-BOOM, FX-CRASH, FX-ROAR
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookLayout.md`
- **Gist:** ParticleFlipbookLayout enum: None, 2×2, 4×4, 8×8 or custom grids.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.3
- **How:** Grid4x4 for VFX_smoke_flip4x4 rows (dustFront, dustWall, dustColumn, roarSheet); all other textures are None.
- **Check:** QA-VFX-01

### L09-0045 · FX-SLOW, FX-BOOM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookMode.md`
- **Gist:** ParticleFlipbookMode enum: Loop, OneShot, PingPong or Random frame playback.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.5, §1.3
- **How:** OneShot spreads the 16 frames over each particle's life, so the frame rate follows particle age; TimeScale slows the dust animation with τ.
- **Check:** QA-VFX-09

### L09-0046 · FX-BOOM, FX-ROAR
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ParticleFlipbookTextureCompatible.md`
- **Gist:** ParticleFlipbookTextureCompatible: flipbooks need a 1024×1024 texture or playback is disabled.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §1.3
- **How:** VFX_smoke_flip4x4 is 1024² (C4 §1.3); any substitute texture must be 1024² or the dust becomes a static sheet.
- **Check:** QA-VFX-01

### L09-0047 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ReservedHighlightId.md`
- **Gist:** ReservedHighlightId enum marks Studio selection and hover Highlight roles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine-reserved, RobloxScript only.
- **Check:** —

### L09-0048 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\reference\engine\enums\ReverbType.md`
- **Gist:** ReverbType enum lists FMOD reverb presets for SoundService.AmbientReverb.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — we set no preset; the inherited value is L09-0349.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark

### L09-0049 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\resources\beyond-the-dark\sound-design.md`
- **Gist:** Space-station case study: a 2D omnipresent bed under 3D spot ambiences that pull the ear around.
- **Verdict:** REFERENCE
- **Applies to:** C5 §3; CinemaCues264.Q.Beast324
- **How:** Only the 2D bed half is used: all sounds are 2D and perspective changes are row swaps at S01→S02 and S02→S03 with 0.05 s crossfades.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound

### L09-0050 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\dynamic-effects.md`
- **Gist:** Guide to legacy dynamic effects on a Sound or SoundGroup; notes a newer wired audio-effect system exists.
- **Verdict:** REFERENCE
- **Applies to:** C5 §4.5 (R-D8)
- **How:** Confirms the equaliser may sit on the SoundGroup, the basis of R-D8; the newer wired effects are not taken because CinemaAudio264 is unchanged.
- **Check:** R-D8 probe

### L09-0051 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\groups.md`
- **Gist:** Guide to SoundGroups as mixers, nesting, multipliers and ducking; now discouraged in favour of audio objects.
- **Verdict:** REFERENCE
- **Applies to:** C5 §10.2; CinemaAudio264
- **How:** CinemaAudio264 already uses two groups; the line duck is a group multiplier. No new group, no nesting.
- **Check:** QA-AUD-02

### L09-0052 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\index.md`
- **Gist:** Index page linking the sound objects, sound groups and dynamic effects guides.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — content carried by L09-0050, L09-0051 and L09-0053.
- **Check:** —

### L09-0053 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\sound\objects.md`
- **Gist:** Guide to Sound objects: positional versus background audio, volume, roll-off, PlaybackSpeed, TimePosition and looping.
- **Verdict:** REFERENCE
- **Applies to:** C5 §4.2; CinemaCues264.Q.Beast324
- **How:** PlaybackSpeed moves pitch and length together, so the slow beds are staged copies at k ≈ 0.72 / 0.45, not rate 0.1 (3.3 octaves down).
- **Check:** QA-AUD-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\core\building

### L09-0054 · global
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\curriculums\core\building\customize-global-lighting.md`
- **Gist:** Tutorial setting Lighting then Atmosphere properties to match a sample island look.
- **Verdict:** REFERENCE
- **Applies to:** BeastStage324; C4 §3.1
- **How:** Its order (Lighting, then Atmosphere) is Stage.Apply's order; the Assistant workflow is not used.
- **Check:** QA-LIF-02

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting

### L09-0055 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\create-flickering-lights.md`
- **Gist:** Tutorial scripting a light's brightness along a NumberSequence loop to flicker.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C4 §3.3: no light flickers.
- **Check:** —

### L09-0056 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\enhance-indoor-environments.md`
- **Gist:** Tutorial balancing realistic indoor lighting with candles, lamps, exposure and contrast.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the arena is outdoor under one sun.
- **Check:** —

### L09-0057 · S01–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\enhance-outdoor-environments.md`
- **Gist:** Tutorial for realistic outdoor lighting: time of day, ambient, skybox, atmosphere, then local PointLights with shadows.
- **Verdict:** REFERENCE
- **Applies to:** C4 §2–3; BeastStage324
- **How:** The sequence mirrors G1 then LOOK; its step enabling PointLight shadows is rejected (Shadows false, C4 §1.1).
- **Check:** QA-VFX-04

### L09-0058 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\lighting\light-with-props.md`
- **Gist:** Tutorial placing point, spot and surface lights on map props.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — prop lighting; our three PointLights are at L09-0026.
- **Check:** —

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\vfx

### L09-0059 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\tutorials\use-case-tutorials\vfx\use-particles-for-explosions.md`
- **Gist:** Tutorial building a burst explosion from a disabled emitter fired with Emit in a script.
- **Verdict:** REFERENCE
- **Applies to:** BeastFX324; C4 §4.8–4.9
- **How:** Same burst pattern: disabled emitters fired by Emit(n) once per τ crossing; the tutorial's lethal trap logic is not used.
- **Check:** QA-VFX-03

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera

### L09-0060 · S00–S09
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Documents\workspace\camera\index.md`
- **Gist:** Guide to the default camera settings and to scripting a replacement camera.
- **Verdict:** REFERENCE
- **Applies to:** BeastDirector324; C7 §5.3
- **How:** Scripted cameras need CameraType Scriptable; the lease saves CameraType, CameraSubject, Focus and FieldOfView and restores them only if the lease is still ours.
- **Check:** QA-LIF-05

## 08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes

### L09-0061 · —
- **Path:** `08 Scripting and APIs\Development Encyclopedia\Official Roblox Reference\Indexes\sound.md`
- **Gist:** Index of the four imported sound guides.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — same list as L09-0052.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere

### L09-0062 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Color - property.md`
- **Gist:** Atmosphere.Color tints the air, most visible with raised Haze.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 (BeastAir324); C4 §2.5
- **How:** Color 232, 170, 112 (hue 29°) with Haze 2.0: the stock blue sky becomes warm haze.
- **Check:** QA-VFX-07

### L09-0063 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Decay - property.md`
- **Gist:** Atmosphere.Decay is the hue away from the sun, visible only with Haze and Glare above zero.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §2.5
- **How:** Decay 184, 120, 76 (hue 24°) instead of 281's red 160, 64, 46; Haze 2.0 and Glare 0.25 make it visible.
- **Check:** QA-VFX-07

### L09-0064 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Density - property.md`
- **Gist:** Atmosphere.Density sets how much air hides world objects; it does not dim the skybox directly.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §2.5
- **How:** 0.38; G1 may move it ±0.1 so the arcade at 120 studs and both fighters stay readable.
- **Check:** QA-VIS-01

### L09-0065 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Glare - property.md`
- **Gist:** Atmosphere.Glare adds sunlight glow around the sun when Haze is above zero.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §2.5
- **How:** 0.25, below 281's 0.4–0.5, because FX-SUN already supplies the glare.
- **Check:** QA-VFX-06

### L09-0066 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Haze - property.md`
- **Gist:** Atmosphere.Haze sets haziness above the horizon and into the distance.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §2.5
- **How:** 2.0, following 281's denser no-skybox haze.
- **Check:** QA-VIS-01

### L09-0067 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Atmosphere\Offset - property.md`
- **Gist:** Atmosphere.Offset controls light transmission between camera and sky; low values can ghost distant shapes.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §2.5
- **How:** 0.20, balanced against Density 0.38 and checked in the G1 still.
- **Check:** QA-VIS-01

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment

### L09-0068 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Axis - property.md`
- **Gist:** Attachment.Axis is the attachment's X direction; setting it re-projects SecondaryAxis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — orientation is written once through Attachment.CFrame (L09-0069).
- **Check:** —

### L09-0069 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\CFrame - property.md`
- **Gist:** Attachment.CFrame is the attachment's offset from its parent, mirrored in Position and Orientation.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; BeastDirector324; C4 §8.4–8.5, §3.3
- **How:** planeNormal and dir aim each emitter attachment (+Y along the A direction for Disc fans); Light324 sits at (1.6, 1.4, −2.6) × sB on Battle Beast's Torso.
- **Check:** QA-VFX-08

### L09-0070 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\GetConstraints - method.md`
- **Gist:** Attachment:GetConstraints lists constraints using the attachment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no constraints; carriers are anchored.
- **Check:** —

### L09-0071 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Orientation - property.md`
- **Gist:** Attachment.Orientation gives local rotation in Z, X, Y order.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Euler angles unused; CFrame carries orientation.
- **Check:** —

### L09-0072 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Position - property.md`
- **Gist:** Attachment.Position is the attachment's local translation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the translation part of L09-0069.
- **Check:** —

### L09-0073 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Rotation - property.md`
- **Gist:** Attachment.Rotation is a deprecated Z, Y, X local rotation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated.
- **Check:** —

### L09-0074 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\SecondaryAxis - property.md`
- **Gist:** Attachment.SecondaryAxis is the attachment's Y direction, kept orthogonal to Axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0068.
- **Check:** —

### L09-0075 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\Visible - property.md`
- **Gist:** Attachment.Visible renders a debug sphere at the attachment in play.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — runtime never shows carriers. Proposal for C8: the harness may toggle it on carriers under BeastQA324FX for placement checks.
- **Check:** —

### L09-0076 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldAxis - property.md`
- **Gist:** Attachment.WorldAxis is the world-space X direction of the attachment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0068.
- **Check:** —

### L09-0077 · FX-CLASH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldCFrame - property.md`
- **Gist:** Attachment.WorldCFrame is the attachment's world frame, parent CFrame times its own.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §8.4, open question 6
- **How:** Emission direction comes from the world frame (carrier × attachment). G1 checks with one test emitter that Disc/Outward fans in the attachment's XZ plane.
- **Check:** QA-VFX-08

### L09-0078 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldOrientation - property.md`
- **Gist:** Attachment.WorldOrientation gives world rotation angles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Euler angles unused.
- **Check:** —

### L09-0079 · FX-CLASH, FX-BOOM, FX-CRASH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldPosition - property.md`
- **Gist:** Attachment.WorldPosition is the attachment's world position; setting it rewrites Position.
- **Verdict:** APPLIED
- **Applies to:** QA324; BeastFX324; C8 QA-VFX-08
- **How:** The origins probe reads each burst attachment's WorldPosition against the K-05/K-06 contact point (≤ 0.3) and K-07 (≤ 0.5); PointLights emanate from it.
- **Check:** QA-VFX-08

### L09-0080 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Attachment\WorldSecondaryAxis - property.md`
- **Gist:** Attachment.WorldSecondaryAxis is the world-space Y direction.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0068.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer

### L09-0081 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\Bypass - property.md`
- **Gist:** AudioEqualizer.Bypass passes audio through unaffected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — new audio API unused (L09-0010).
- **Check:** —

### L09-0082 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetConnectedWires - method.md`
- **Gist:** AudioEqualizer:GetConnectedWires lists wires on a pin.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0010).
- **Check:** —

### L09-0083 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetInputPins - method.md`
- **Gist:** AudioEqualizer:GetInputPins returns its input pin name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0010).
- **Check:** —

### L09-0084 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\GetOutputPins - method.md`
- **Gist:** AudioEqualizer:GetOutputPins returns its output pin name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0010).
- **Check:** —

### L09-0085 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\HighGain - property.md`
- **Gist:** AudioEqualizer.HighGain sets high-band gain in decibels, −80 to 10.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — the legacy equivalent used is EqualizerSoundEffect.HighGain (L09-0018, L09-0182).
- **Check:** —

### L09-0086 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\LowGain - property.md`
- **Gist:** AudioEqualizer.LowGain sets low-band gain in decibels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0018, L09-0183.
- **Check:** —

### L09-0087 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\MidGain - property.md`
- **Gist:** AudioEqualizer.MidGain sets mid-band gain in decibels.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0018, L09-0184.
- **Check:** —

### L09-0088 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\MidRange - property.md`
- **Gist:** AudioEqualizer.MidRange moves the two crossover frequencies between 200 and 20,000 Hz.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the legacy equaliser's crossovers are fixed at 400 and 4000 Hz.
- **Check:** —

### L09-0089 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioEqualizer\WiringChanged - event.md`
- **Gist:** AudioEqualizer.WiringChanged fires when a wire connects or disconnects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb

### L09-0090 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Bypass - property.md`
- **Gist:** AudioReverb.Bypass passes audio through unaffected.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0091 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DecayRatio - property.md`
- **Gist:** AudioReverb.DecayRatio sets high-frequency decay relative to overall decay.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0092 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DecayTime - property.md`
- **Gist:** AudioReverb.DecayTime sets seconds until the reverb dies away.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0093 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Density - property.md`
- **Gist:** AudioReverb.Density sets how many reflections are generated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0094 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\Diffusion - property.md`
- **Gist:** AudioReverb.Diffusion sets how smooth simulated surfaces are.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0095 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\DryLevel - property.md`
- **Gist:** AudioReverb.DryLevel sets the unaltered signal's gain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0096 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\EarlyDelayTime - property.md`
- **Gist:** AudioReverb.EarlyDelayTime sets the delay before reverberation starts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0097 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetConnectedWires - method.md`
- **Gist:** AudioReverb:GetConnectedWires lists wires on a pin.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0011).
- **Check:** —

### L09-0098 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetInputPins - method.md`
- **Gist:** AudioReverb:GetInputPins returns its input pin.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0011).
- **Check:** —

### L09-0099 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\GetOutputPins - method.md`
- **Gist:** AudioReverb:GetOutputPins returns its output pin.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires (L09-0011).
- **Check:** —

### L09-0100 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\HighCutFrequency - property.md`
- **Gist:** AudioReverb.HighCutFrequency low-pass filters what enters the reverb.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0101 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LateDelayTime - property.md`
- **Gist:** AudioReverb.LateDelayTime sets the delay before diffuse reverberation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0102 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LowShelfFrequency - property.md`
- **Gist:** AudioReverb.LowShelfFrequency sets the frequency below which reverb lows are shaped.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0103 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\LowShelfGain - property.md`
- **Gist:** AudioReverb.LowShelfGain boosts or cuts the reverb's low content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0104 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\ReferenceFrequency - property.md`
- **Gist:** AudioReverb.ReferenceFrequency splits low and high decay speeds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0105 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\WetLevel - property.md`
- **Gist:** AudioReverb.WetLevel sets the reverberated signal's gain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0011).
- **Check:** —

### L09-0106 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\AudioReverb\WiringChanged - event.md`
- **Gist:** AudioReverb.WiringChanged fires when a wire connects or disconnects.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no wires.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam

### L09-0107 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Attachment0 - property.md`
- **Gist:** Beam.Attachment0 is the beam's start and first Bézier control point; its orientation and CurveSize0 place the second point.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** In the FX-SUN fallback, each layer's two attachments sit on the sky carrier 2·size apart along the camera's up axis, re-placed every frame after the camera update.
- **Check:** QA-CAM-10, QA-VFX-05

### L09-0108 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Attachment1 - property.md`
- **Gist:** Beam.Attachment1 is the beam's end and last Bézier control point.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — paired with L09-0107.
- **Check:** —

### L09-0109 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Brightness - property.md`
- **Gist:** Beam.Brightness scales emitted light when LightInfluence is below 1.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 (sky fallback); C4 §1.2
- **How:** Fallback Beams use LightInfluence 0, so Brightness must stay at its default 1 or the disc could exceed 255, 232, 190 and read white.
- **Check:** QA-VFX-06

### L09-0110 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Color - property.md`
- **Gist:** Beam.Color is a ColorSequence across the beam's segments, tinting its texture.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** Constant colours copied from the particle layers: core 255, 232, 190; halo 255, 214, 160; rays 255, 226, 184.
- **Check:** QA-VFX-07

### L09-0111 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\CurveSize0 - property.md`
- **Gist:** Beam.CurveSize0 places the second Bézier control point along Attachment0's axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — fallback Beams are straight; curves stay 0.
- **Check:** —

### L09-0112 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\CurveSize1 - property.md`
- **Gist:** Beam.CurveSize1 places the third Bézier control point along Attachment1's axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0111.
- **Check:** —

### L09-0113 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Enabled - property.md`
- **Gist:** Beam.Enabled shows or hides the beam's segments.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** Fallback Beams are built disabled and enabled only when G1 selects the fallback; BeastQA324FX = false hides them with the particles.
- **Check:** QA-VFX-05

### L09-0114 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LightEmission - property.md`
- **Gist:** Beam.LightEmission blends from normal (0) to additive (1) over what is behind.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §1.2, §2.4
- **How:** 0 for the core (normal blend can never sum to white), 0.15 halo, 0.10 rays, as the particle layers.
- **Check:** QA-VFX-06

### L09-0115 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LightInfluence - property.md`
- **Gist:** Beam.LightInfluence sets how much scene lighting affects the beam.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** 0 on all three layers, so the sun keeps its authored colour in every shot.
- **Check:** QA-VFX-07

### L09-0116 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\LocalTransparencyModifier - property.md`
- **Gist:** Beam.LocalTransparencyModifier is a client-only transparency multiplier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — transparency is set directly.
- **Check:** —

### L09-0117 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Segments - property.md`
- **Gist:** Beam.Segments sets how many straight pieces form the beam; sequences need enough segments to show.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324 (sky fallback)
- **How:** The fallback uses constant colour and transparency, so the default 10 is kept; never set below 2 or the stretched disc distorts.
- **Check:** QA-VIS-01

### L09-0118 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\SetTextureOffset - method.md`
- **Gist:** Beam:SetTextureOffset resets or sets the texture cycle offset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — textures do not scroll.
- **Check:** —

### L09-0119 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Texture - property.md`
- **Gist:** Beam.Texture is the image drawn along the beam; unset or loading shows a solid strip.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.3
- **How:** orb for core and halo, VFX_flare for rays, both in the preloaded bank, so no solid strip shows while loading.
- **Check:** QA-VFX-01

### L09-0120 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureContent - property.md`
- **Gist:** Beam.TextureContent is the Content-typed twin of Texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0119.
- **Check:** —

### L09-0121 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureMode - property.md`
- **Gist:** Beam.TextureMode sets how the texture scales and repeats against TextureLength.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** Stretch with TextureLength 1: exactly one disc image across the beam, whatever its length.
- **Check:** QA-VIS-01

### L09-0122 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\TextureSpeed - property.md`
- **Gist:** Beam.TextureSpeed scrolls the texture along the beam.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — static sun; speed 0.
- **Check:** —

### L09-0123 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Transparency - property.md`
- **Gist:** Beam.Transparency is a NumberSequence across the beam's segments.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** Constant 0.12 core, 0.72 halo, 0.80 rays; ReducedFlashes changes nothing for the sun.
- **Check:** QA-VFX-06

### L09-0124 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Width0 - property.md`
- **Gist:** Beam.Width0 is the width in studs at Attachment0, interpolating to Width1.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (sky fallback); C4 §2.4
- **How:** Width equals the layer size, 12.6 / 52.5 / 84.3 studs × the shot size key (0.85–1.15), so the beam is square.
- **Check:** QA-CAM-10

### L09-0125 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\Width1 - property.md`
- **Gist:** Beam.Width1 is the width at Attachment1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — equal to Width0 (L09-0124).
- **Check:** —

### L09-0126 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Beam\ZOffset - property.md`
- **Gist:** Beam.ZOffset shifts the beam toward or away from the camera to avoid z-fighting.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the sun stands alone at 300 studs; no overlap to sort.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect

### L09-0127 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Intensity - property.md`
- **Gist:** BloomEffect.Intensity sets how strongly blooming colours add to themselves.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (BeastBloom324); C4 §3.7
- **How:** 0.25, between 281's 0.4 and 323's 0.3, because nothing is designed to bloom.
- **Check:** QA-VFX-04, QA-VFX-06

### L09-0128 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Size - property.md`
- **Gist:** BloomEffect.Size sets bloom radius in pixels; 0 disables the bleed.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.7
- **How:** 24 px.
- **Check:** QA-VFX-06

### L09-0129 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\BloomEffect\Threshold - property.md`
- **Gist:** BloomEffect.Threshold sets how bright a colour must be before it blooms; at 1 only pure white blooms.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.7
- **How:** 1.4 (≥ 1.25 required); the normal-blended sun at 255, 232, 190 and hit cores at emission ≤ 0.35 stay under it.
- **Check:** QA-VFX-04, QA-VFX-06

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera

### L09-0130 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CFrame - property.md`
- **Gist:** Camera.CFrame sets the camera pose; default camera scripts overwrite it unless CameraType is Scriptable.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; BeastChoreography324 (C.Camera); C7 §5.5
- **How:** Every frame the director sets CameraType Scriptable, then CFrame = C.Camera(τ, t, flags), so cuts land exactly on the 8.3 frames.
- **Check:** QA-CAM-01, QA-CAM-02, QA-CAM-03

### L09-0131 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\CoordinateFrame - property.md`
- **Gist:** Camera.CoordinateFrame is the deprecated old name of Camera.CFrame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0130.
- **Check:** —

### L09-0132 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\DiagonalFieldOfView - property.md`
- **Gist:** Camera.DiagonalFieldOfView reads or sets FOV corner to corner.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — FOV is written as vertical FieldOfView (L09-0133).
- **Check:** —

### L09-0133 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\FieldOfView - property.md`
- **Gist:** Camera.FieldOfView is the vertical FOV, clamped 1–120 degrees, default 70.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C1 §1.4
- **How:** C1's lens per shot with punches −3 % (land1), −5 % (K-05), −10 % (K-06), −4 % (land2); punches are removed with CameraShake off or ReducedMotion.
- **Check:** QA-CAM-05, QA-CAM-08

### L09-0134 · S04, S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\FieldOfViewMode - property.md`
- **Gist:** Camera.FieldOfViewMode decides which FOV axis stays constant when the viewport changes.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324; C1; C8 QA-CAM-05
- **How:** The cut assumes the default Vertical: the vertical framing holds and 21:9 only widens, so 4:3 is the tight case. The director neither writes nor saves it.
- **Check:** QA-CAM-05, QA-CAM-10

### L09-0135 · S05, FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\Focus - property.md`
- **Gist:** Camera.Focus tells the engine where to prioritise lighting; it does not follow a Scriptable camera, and far PointLights may not render.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C7 §5.5
- **How:** The director writes cam.Focus = CFrame.new(focus) every frame with C1's focus at the action, so the actor lights and the K-05/K-06 FX light render in every lens.
- **Check:** QA-VFX-04, QA-VIS-02

### L09-0136 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetLargestCutoffDistance - method.md`
- **Gist:** Camera:GetLargestCutoffDistance is a deprecated PopperCam obstruction helper.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; clearance is authored and probed (QA-CAM-04).
- **Check:** —

### L09-0137 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetPanSpeed - method.md`
- **Gist:** Camera:GetPanSpeed is a deprecated, broken pan-speed query.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated.
- **Check:** —

### L09-0138 · S04, S08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetPartsObscuringTarget - method.md`
- **Gist:** Camera:GetPartsObscuringTarget returns parts blocking lines of sight from the camera to given points.
- **Verdict:** REFERENCE
- **Applies to:** QA324; C8 QA-CAM-04
- **How:** Proposal for C8: in the harness, cast from each lens to both torsos in S04 and S08a as a second check on the ruins clearance and on occluders hiding a fighter.
- **Check:** QA-CAM-04

### L09-0139 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetRenderCFrame - method.md`
- **Gist:** Camera:GetRenderCFrame returns the rendered pose including VR head motion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no VR path; CFrame is the rendered pose.
- **Check:** —

### L09-0140 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetRoll - method.md`
- **Gist:** Camera:GetRoll returns roll applied by the deprecated SetRoll.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; roll is part of the authored CFrame (QA-CAM-07).
- **Check:** —

### L09-0141 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\GetTiltSpeed - method.md`
- **Gist:** Camera:GetTiltSpeed is a deprecated, broken tilt-speed query.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated.
- **Check:** —

### L09-0142 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\HeadLocked - property.md`
- **Gist:** Camera.HeadLocked tracks VR head motion into the view.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only.
- **Check:** —

### L09-0143 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\HeadScale - property.md`
- **Gist:** Camera.HeadScale scales the world for VR users.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only.
- **Check:** —

### L09-0144 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\Interpolate - method.md`
- **Gist:** Camera:Interpolate is a deprecated linear camera tween.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; the camera is evaluated analytically every frame.
- **Check:** —

### L09-0145 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\InterpolationFinished - event.md`
- **Gist:** Camera.InterpolationFinished fires when Interpolate ends.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0144.
- **Check:** —

### L09-0146 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\MaxAxisFieldOfView - property.md`
- **Gist:** Camera.MaxAxisFieldOfView is FOV along the viewport's longest axis.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — FieldOfView carries the lens (L09-0133).
- **Check:** —

### L09-0147 · S04, FX-LAUNCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\NearPlaneZ - property.md`
- **Gist:** Camera.NearPlaneZ is the near clip distance; anything closer is not drawn.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastChoreography324; BeastFX324; C1; C4 §5.3
- **How:** Torn rocks crossing the S04 lens vanish if they pass inside the near plane. C4's per-rock moves (±2 in x0, ±4 in vy) must also keep them beyond it, as the 0.6 / 0.5 clearances do for set and actors.
- **Check:** QA-CAM-04

### L09-0148 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\PanUnits - method.md`
- **Gist:** Camera:PanUnits pans the camera in 45-degree steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated legacy control.
- **Check:** —

### L09-0149 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ScreenPointToRay - method.md`
- **Gist:** Camera:ScreenPointToRay builds a ray from a screen pixel with the GUI inset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no screen picking in the cut.
- **Check:** —

### L09-0150 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\SetRoll - method.md`
- **Gist:** Camera:SetRoll applies roll after CFrame; outdated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; S04's roll is path in the CFrame.
- **Check:** —

### L09-0151 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\TiltUnits - method.md`
- **Gist:** Camera:TiltUnits tilts the camera in 10-degree steps.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated legacy control.
- **Check:** —

### L09-0152 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ViewportPointToRay - method.md`
- **Gist:** Camera:ViewportPointToRay builds a ray from a viewport pixel.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no screen picking.
- **Check:** —

### L09-0153 · S00–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ViewportSize - property.md`
- **Gist:** Camera.ViewportSize is the device safe-area size in UI units.
- **Verdict:** REFERENCE
- **Applies to:** QA324; C8 QA-CAM-05
- **How:** QA-CAM-05 evaluates witnesses at 16:9, 4:3, 21:9 and 19.5:9 analytically; the Play spot-check reads ViewportSize to know which aspect it is actually checking.
- **Check:** QA-CAM-05

### L09-0154 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\VRTiltAndRollEnabled - property.md`
- **Gist:** Camera.VRTiltAndRollEnabled applies tilt and roll for VR users.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — VR only.
- **Check:** —

### L09-0155 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\WorldToScreenPoint - method.md`
- **Gist:** Camera:WorldToScreenPoint projects a point with the GUI inset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0156.
- **Check:** —

### L09-0156 · S04
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\WorldToViewportPoint - method.md`
- **Gist:** Camera:WorldToViewportPoint projects a world point to viewport pixels and depth without the GUI inset.
- **Verdict:** REFERENCE
- **Applies to:** QA324; C8 QA-CAM-10, QA-CAM-05
- **How:** Proposal for C8: in the Play spot-check, project both torsos and camera.Position + Ŝ·300 at 8.10–8.40 to confirm the analytic splash-frame thirds.
- **Check:** QA-CAM-10

### L09-0157 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Camera\ZoomToExtents - method.md`
- **Gist:** Camera:ZoomToExtents frames a bounding box in the viewport.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — every lens is authored.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect

### L09-0158 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Brightness - property.md`
- **Gist:** ColorCorrectionEffect.Brightness shifts pixel brightness from −1 (black) to 1 (white).
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (BeastGrade324); C4 §3.5
- **How:** 0 except the latched flash frames: +0.02 / +0.01 at 9.00 and +0.04 / +0.02 at 9.30.
- **Check:** QA-VFX-02, QA-VFX-06

### L09-0159 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Contrast - property.md`
- **Gist:** ColorCorrectionEffect.Contrast widens or narrows light–dark separation.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.6
- **How:** Real-t keys +0.10 to +0.16, peaking in the slow window (S04).
- **Check:** QA-VIS-01

### L09-0160 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\Saturation - property.md`
- **Gist:** ColorCorrectionEffect.Saturation raises or lowers colour intensity down to grey at −1.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.6
- **How:** Real-t keys +0.04 (S04) to +0.16 (the S09 payoff).
- **Check:** QA-VIS-01

### L09-0161 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ColorCorrectionEffect\TintColor - property.md`
- **Gist:** ColorCorrectionEffect.TintColor multiplies each RGB channel.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.5–3.6
- **How:** Warm tints 255, 232–240, 204–224; flash tint 255, 232, 206; every value within QA-VFX-07's warm band.
- **Check:** QA-VFX-07

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider

### L09-0162 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\AssetFetchFailed - event.md`
- **Gist:** ContentProvider.AssetFetchFailed fires with the id of an asset that failed to load.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the PreloadAsync callback already reports each status (L09-0168).
- **Check:** —

### L09-0163 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\BaseUrl - property.md`
- **Gist:** ContentProvider.BaseUrl is the read-only asset download host.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — engine plumbing.
- **Check:** —

### L09-0164 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\GetAssetFetchStatus - method.md`
- **Gist:** ContentProvider:GetAssetFetchStatus returns an asset's fetch status.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — readiness is the stage's folder check with a 1.00 s black hold, not per-asset status.
- **Check:** —

### L09-0165 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\GetAssetFetchStatusChangedSignal - method.md`
- **Gist:** ContentProvider:GetAssetFetchStatusChangedSignal fires when a fetch status changes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0164.
- **Check:** —

### L09-0166 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\ListEncryptedAssets - method.md`
- **Gist:** ContentProvider:ListEncryptedAssets lists assets with registered keys.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0167 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\Preload - method.md`
- **Gist:** ContentProvider:Preload is the deprecated single-asset preload.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — superseded by L09-0168.
- **Check:** —

### L09-0168 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\PreloadAsync - method.md`
- **Gist:** ContentProvider:PreloadAsync yields until listed instances' assets load; it skips SurfaceAppearance and MaterialVariant and never errors on failure.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastDirector324; CinemaAudio264; C5 R-D4; C7 §5 (want)
- **How:** It yields, so it runs at module load or in a spawned thread, never inside new() or the render step. C7's want list names SurfaceAppearances, which it silently skips (open question 2).
- **Check:** QA-AUD-04, QA-PERF-01

### L09-0169 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterDefaultEncryptionKey - method.md`
- **Gist:** ContentProvider:RegisterDefaultEncryptionKey sets a fallback decryption key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0170 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterDefaultSessionKey - method.md`
- **Gist:** ContentProvider:RegisterDefaultSessionKey registers a session-encrypted default key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0171 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterEncryptedAsset - method.md`
- **Gist:** ContentProvider:RegisterEncryptedAsset sets a key for one asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0172 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RegisterSessionEncryptedAsset - method.md`
- **Gist:** ContentProvider:RegisterSessionEncryptedAsset sets a session-encrypted key for one asset.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0173 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\RequestQueueSize - property.md`
- **Gist:** ContentProvider.RequestQueueSize counts queued downloads; not meant for loading bars.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — readiness does not poll the queue (folder check plus 1.00 s hold).
- **Check:** —

### L09-0174 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\UnregisterDefaultEncryptionKey - method.md`
- **Gist:** ContentProvider:UnregisterDefaultEncryptionKey clears the fallback key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

### L09-0175 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ContentProvider\UnregisterEncryptedAsset - method.md`
- **Gist:** ContentProvider:UnregisterEncryptedAsset removes one asset's key.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no encrypted assets.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DataModel

### L09-0176 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DataModel\lighting - property.md`
- **Gist:** DataModel.lighting is the deprecated reference to the Lighting service.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated; modules use GetService.
- **Check:** —

### L09-0177 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DataModel\RunService - property.md`
- **Gist:** DataModel.RunService is a read-only reference to RunService.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — GetService is used; behaviour at L09-0028.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect

### L09-0178 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\FarIntensity - property.md`
- **Gist:** DepthOfFieldEffect.FarIntensity is the blur strength beyond the focus band.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (BeastFocus324); C1; C4 §3.7
- **How:** C1's per-shot value, capped at 0.3 by C4.
- **Check:** QA-VIS-02

### L09-0179 · S01–S09
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\FocusDistance - property.md`
- **Gist:** DepthOfFieldEffect.FocusDistance is the in-focus distance from the camera in studs.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C1
- **How:** C1 keys it on the subject; on K-05 and K-06 frames both contact witnesses lie in focus.
- **Check:** QA-VIS-02

### L09-0180 · S05
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\InFocusRadius - property.md`
- **Gist:** DepthOfFieldEffect.InFocusRadius is the unblurred band on both sides of the focus distance.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C1
- **How:** Wide enough in S05 to hold both torsos and the contact point sharp.
- **Check:** QA-VIS-02

### L09-0181 · S04, FX-LAUNCH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\DepthOfFieldEffect\NearIntensity - property.md`
- **Gist:** DepthOfFieldEffect.NearIntensity is the blur strength between the camera and the focus band.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; C4 §3.7
- **How:** Fixed at 0: near blur would smear the torn rocks across the S04 lens.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect

### L09-0182 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\HighGain - property.md`
- **Gist:** EqualizerSoundEffect.HighGain sets the gain of frequencies above 4000 Hz, −80 to 10 dB.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (R-D8); C5 §4.5
- **How:** HighGain = −14·(1 − r)/0.9 with r = C.Rate(t): 0 dB at real speed, −14 dB at rate 0.1; removed at 8.75.
- **Check:** R-D8 probe (±0.5 dB)

### L09-0183 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\LowGain - property.md`
- **Gist:** EqualizerSoundEffect.LowGain sets the gain of frequencies below 400 Hz.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (R-D8); C5 §4.5
- **How:** Held at 0 so the slowed drone and pulse keep their weight.
- **Check:** R-D8 probe

### L09-0184 · S04, FX-SLOW
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\EqualizerSoundEffect\MidGain - property.md`
- **Gist:** EqualizerSoundEffect.MidGain sets the gain between 400 and 4000 Hz.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324 (R-D8); C5 §4.5
- **How:** MidGain = −4·(1 − r)/0.9: a mild dulling under the high cut.
- **Check:** R-D8 probe

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion

### L09-0185 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\BlastPressure - property.md`
- **Gist:** Explosion.BlastPressure sets the force on parts inside the blast radius.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019); props move on τ tracks.
- **Check:** —

### L09-0186 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\BlastRadius - property.md`
- **Gist:** Explosion.BlastRadius sets the explosion's area of effect, 0–100 studs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019).
- **Check:** —

### L09-0187 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\DestroyJointRadiusPercent - property.md`
- **Gist:** Explosion.DestroyJointRadiusPercent sets the inner share of the radius that breaks joints.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion; doubles must never lose joints (L09-0019).
- **Check:** —

### L09-0188 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\ExplosionType - property.md`
- **Gist:** Explosion.ExplosionType sets whether Terrain is cratered.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0038.
- **Check:** —

### L09-0189 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Hit - event.md`
- **Gist:** Explosion.Hit fires for each part in the radius with its distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019).
- **Check:** —

### L09-0190 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\LocalTransparencyModifier - property.md`
- **Gist:** Explosion.LocalTransparencyModifier fades the stock explosion visual locally.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019).
- **Check:** —

### L09-0191 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Position - property.md`
- **Gist:** Explosion.Position is the world-space blast centre.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019).
- **Check:** —

### L09-0192 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\TimeScale - property.md`
- **Gist:** Explosion.TimeScale slows or freezes the stock explosion's particles.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion; slow motion uses ParticleEmitter.TimeScale (L09-0260).
- **Check:** —

### L09-0193 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Explosion\Visible - property.md`
- **Gist:** Explosion.Visible hides the stock visual while keeping the blast's effect.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Explosion (L09-0019).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight

### L09-0194 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\Adornee - property.md`
- **Gist:** Highlight.Adornee applies a highlight to an instance outside its parent chain.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0195 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\DepthMode - property.md`
- **Gist:** Highlight.DepthMode chooses always-on-top or occluded display.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0039.
- **Check:** —

### L09-0196 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\Enabled - property.md`
- **Gist:** Highlight.Enabled toggles a highlight; disabled ones still take a slot.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0197 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\FillColor - property.md`
- **Gist:** Highlight.FillColor sets the interior overlay colour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0198 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\FillTransparency - property.md`
- **Gist:** Highlight.FillTransparency sets the interior overlay transparency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0199 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\OutlineColor - property.md`
- **Gist:** Highlight.OutlineColor sets the silhouette outline colour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

### L09-0200 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Highlight\OutlineTransparency - property.md`
- **Gist:** Highlight.OutlineTransparency sets the outline transparency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no Highlight (L09-0020).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting

### L09-0201 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Ambient - property.md`
- **Gist:** Lighting.Ambient tints sky-occluded areas, so long as each channel stays at or below OutdoorAmbient's.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 (LOOK, SAVED); C4 §3.1
- **How:** 128, 112, 100: every channel is below OutdoorAmbient 156, 136, 118, so the hue stays confined to shade; 281's red 112, 62, 48 is not used.
- **Check:** QA-VFX-07, QA-LIF-02

### L09-0202 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Brightness - property.md`
- **Gist:** Lighting.Brightness sets the sun or moon's illumination strength.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 2.3, a high hot sun (281 used 2.2).
- **Check:** QA-VIS-01, QA-LIF-02

### L09-0203 · G1
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ClockTime - property.md`
- **Gist:** Lighting.ClockTime is the time of day in hours; it does not advance unless a script changes it; not replicated.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; QA324 (G1); C4 §2.2–2.3
- **How:** Set client-side to the G1 result (planning 15.9) for the sun gate; saved and restored like the other 13 properties.
- **Check:** G1 sun gate, QA-LIF-02

### L09-0204 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ColorShift_Bottom - property.md`
- **Gist:** Lighting.ColorShift_Bottom tints surfaces facing away from the sun.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 110, 104, 120, a cool low bounce opposite the warm key (saturation 0.13, so it passes QA-VFX-07); 281's red 60, 20, 20 is rejected.
- **Check:** QA-VFX-07

### L09-0205 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ColorShift_Top - property.md`
- **Gist:** Lighting.ColorShift_Top tints surfaces facing the sun.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 255, 216, 170, the sun's tint on lit faces and rims.
- **Check:** QA-VFX-07

### L09-0206 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\EnvironmentDiffuseScale - property.md`
- **Gist:** Lighting.EnvironmentDiffuseScale adds sky-derived ambient; raising it calls for lower Ambient values.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 0.5 from 281; the ambients are held mid-level for that reason.
- **Check:** QA-VIS-01

### L09-0207 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\EnvironmentSpecularScale - property.md`
- **Gist:** Lighting.EnvironmentSpecularScale makes smooth surfaces reflect the environment.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 0.6 from 281: the mace and armour pick up the warm sky.
- **Check:** QA-VIS-01

### L09-0208 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ExposureCompensation - property.md`
- **Gist:** Lighting.ExposureCompensation biases exposure before tonemapping, −5 to 5.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 0, saved and restored, so the map's exposure never leaks into the hit frames.
- **Check:** QA-VFX-06, QA-LIF-02

### L09-0209 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ExtendLightRangeTo120 - property.md`
- **Gist:** Lighting.ExtendLightRangeTo120 is unused; local light range is always clamped to 120.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — non-scriptable; our range ceiling of 28 is far below the clamp.
- **Check:** —

### L09-0210 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogColor - property.md`
- **Gist:** Lighting.FogColor is the fog hue; fog properties are hidden while an Atmosphere exists.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324 (SAVED); C4 §3.1
- **How:** Inert while BeastAir324 is applied, but saved and restored so a map without an Atmosphere gets its exact fog back.
- **Check:** QA-LIF-02

### L09-0211 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogEnd - property.md`
- **Gist:** Lighting.FogEnd is the depth where fog becomes opaque; hidden with an Atmosphere.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 100000 in LOOK, inert under BeastAir324; saved and restored (L09-0210).
- **Check:** QA-LIF-02

### L09-0212 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\FogStart - property.md`
- **Gist:** Lighting.FogStart is the depth where fog begins; hidden with an Atmosphere.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 0 in LOOK, inert under BeastAir324; saved and restored (L09-0210).
- **Check:** QA-LIF-02

### L09-0213 · G1
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GeographicLatitude - property.md`
- **Gist:** Lighting.GeographicLatitude shifts the sun and moon path, including the earth's tilt.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; QA324 (G1); C4 §2.2–2.3
- **How:** Planning −61.3 from the fitted declination; the reference states no range, so G1 also searches 0–90 if negative values are rejected.
- **Check:** G1 sun gate

### L09-0214 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMinutesAfterMidnight - method.md`
- **Gist:** Lighting:GetMinutesAfterMidnight returns lighting minutes after midnight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — G1 reads ClockTime directly (L09-0203).
- **Check:** —

### L09-0215 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GetMoonPhase - method.md`
- **Gist:** Lighting:GetMoonPhase always returns 0.75; deprecated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no moon (celestial bodies hidden).
- **Check:** —

### L09-0216 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\GlobalShadows - property.md`
- **Gist:** Lighting.GlobalShadows toggles voxel shadows from the sun; changing it does not fire LightingChanged.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 (SAVED); C4 §3.1
- **How:** true, and newly added to SAVED (281 saved it, 323 did not); restore writes it explicitly.
- **Check:** QA-LIF-02

### L09-0217 · G1, global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\LightingChanged - event.md`
- **Gist:** Lighting.LightingChanged fires when a Lighting property or Sky changes, except shadows and fog.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; G1
- **How:** A map script listening here, or rewriting ClockTime, could move the sun mid-cut. Proposal for C7: G1 searches the place for such writers; if found, the stage re-applies LOOK when it fires (open question 4).
- **Check:** G1 sun gate, QA-LIF-02

### L09-0218 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\LightingStyle - property.md`
- **Gist:** Lighting.LightingStyle declares Realistic or Soft lighting intent.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not written; see L09-0040.
- **Check:** —

### L09-0219 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\OutdoorAmbient - property.md`
- **Gist:** Lighting.OutdoorAmbient tints outdoor areas and is clamped to at least Ambient.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324; C4 §3.1
- **How:** 156, 136, 118 keeps a backlit fighter's shaded side readable.
- **Check:** QA-VIS-01, QA-LIF-02

### L09-0220 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Outlines - property.md`
- **Gist:** Lighting.Outlines toggles legacy part outlines; deprecated.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated.
- **Check:** —

### L09-0221 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\PrioritizeLightingQuality - property.md`
- **Gist:** Lighting.PrioritizeLightingQuality chooses lighting quality over view distance as quality drops.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not written; map setting stands.
- **Check:** —

### L09-0222 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\SetMinutesAfterMidnight - method.md`
- **Gist:** Lighting:SetMinutesAfterMidnight sets TimeOfDay and ClockTime from minutes.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — LOOK writes ClockTime directly.
- **Check:** —

### L09-0223 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\ShadowSoftness - property.md`
- **Gist:** Lighting.ShadowSoftness sets shadow blur for shadow-map technologies.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not written or saved; map value stands.
- **Check:** —

### L09-0224 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\Technology - property.md`
- **Gist:** Lighting.Technology is the deprecated, script-locked lighting mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated and not scriptable.
- **Check:** —

### L09-0225 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Lighting\TimeOfDay - property.md`
- **Gist:** Lighting.TimeOfDay is the 24-hour string form of the lighting time, linked to ClockTime.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324 (SAVED)
- **How:** SAVED holds ClockTime only; restoring it restores TimeOfDay too, so the two are never both saved and written back.
- **Check:** QA-LIF-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D

### L09-0226 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\ChildName - property.md`
- **Gist:** Motor6D.ChildName mirrors Part1's name for animation channel matching.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — read-only, not scriptable; no animation tracks.
- **Check:** —

### L09-0227 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\ParentName - property.md`
- **Gist:** Motor6D.ParentName mirrors Part0's name.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0226.
- **Check:** —

### L09-0228 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Motor6D\Transform - property.md`
- **Gist:** Motor6D.Transform is the animation offset, applied in a batch after PreSimulation and overwritten by an Animator.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — CinematicActors104 poses anchored doubles by CFrame; Transform is never written and no Animator exists (QA-CON-05).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter

### L09-0229 · FX-LAUNCH, FX-SLOW
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Acceleration - property.md`
- **Gist:** ParticleEmitter.Acceleration is a world-axis acceleration on all live particles.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.5, §9.1
- **How:** Gravity and lift on grains, grit and dust act in particle time, so at TimeScale 0.1 a grain thrown at 6.20 hangs on the same arc as the rock beside it.
- **Check:** QA-VFX-09

### L09-0230 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Clear - method.md`
- **Gist:** ParticleEmitter:Clear removes every live particle at once.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — teardown destroys carriers and particles; nothing calls Clear (the Forge runtime has none either).
- **Check:** —

### L09-0231 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Color - property.md`
- **Gist:** ParticleEmitter.Color is a lifetime ColorSequence; with LightEmission above 0, dark colours turn see-through.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.2
- **How:** Every colour from the C4 palette (hue 24–40° or saturation < 0.35); dark warm rims use LightEmission 0 so they keep their value.
- **Check:** QA-VFX-07

### L09-0232 · FX-BOOM, FX-CRASH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Drag - property.md`
- **Gist:** ParticleEmitter.Drag sets how fast particles lose half their speed.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** 0.4–1.2 on dust and dome rows, so residue slows and never re-expands.
- **Check:** QA-VFX-03

### L09-0233 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Emit - method.md`
- **Gist:** ParticleEmitter:Emit instantly emits a given number of particles.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.5, §3.8
- **How:** Each burst fires once per τ crossing (half-open window, LATE 0.25, re-armed on rewind); Low halves counts with a minimum of 1 for MIN1 layers.
- **Check:** QA-VFX-03, QA-NET-01

### L09-0234 · FX-WIND, FX-DIVE
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Enabled - property.md`
- **Gist:** ParticleEmitter.Enabled starts or stops rate emission; existing particles live out their lifetimes.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.5
- **How:** Streams switch on inside their τ windows; carriers are created disabled at new(); residue left after disabling expires naturally.
- **Check:** QA-VFX-05

### L09-0235 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookBlendFrames - property.md`
- **Gist:** ParticleEmitter.FlipbookBlendFrames crossfades or snaps between flipbook frames.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C4 sets no value; the default is kept.
- **Check:** —

### L09-0236 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookFramerate - property.md`
- **Gist:** ParticleEmitter.FlipbookFramerate sets flipbook frames per second, up to 30.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — ignored under OneShot (L09-0045).
- **Check:** —

### L09-0237 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookIncompatible - property.md`
- **Gist:** ParticleEmitter.FlipbookIncompatible holds the error shown for an incompatible flipbook texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0046.
- **Check:** —

### L09-0238 · FX-BOOM, FX-ROAR
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookLayout - property.md`
- **Gist:** ParticleEmitter.FlipbookLayout picks the flipbook grid.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324
- **How:** Grid4x4 on VFX_smoke_flip4x4 rows (L09-0044).
- **Check:** QA-VFX-01

### L09-0239 · FX-BOOM, FX-ROAR
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookMode - property.md`
- **Gist:** ParticleEmitter.FlipbookMode picks how flipbook frames play.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324
- **How:** OneShot on the same rows (L09-0045).
- **Check:** QA-VFX-09

### L09-0240 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookSizeX - property.md`
- **Gist:** ParticleEmitter.FlipbookSizeX sets columns for a custom flipbook.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — Custom layout unused.
- **Check:** —

### L09-0241 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookSizeY - property.md`
- **Gist:** ParticleEmitter.FlipbookSizeY sets rows for a custom flipbook.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0240.
- **Check:** —

### L09-0242 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\FlipbookStartRandom - property.md`
- **Gist:** ParticleEmitter.FlipbookStartRandom starts each particle on a random frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not set; OneShot dust starts on frame one.
- **Check:** —

### L09-0243 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Lifetime - property.md`
- **Gist:** ParticleEmitter.Lifetime is the random age range per new particle; changes spare live particles; 0 stops emission.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.6, §9.1
- **How:** flareCore 0.07–0.09, ringDark 0.32–0.36, residue 0.6–1.8, sun 30; every impact layer clears within 2.0 τ-seconds.
- **Check:** QA-VFX-03, QA-VFX-05

### L09-0244 · FX-CLASH, FX-BOOM, FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LightEmission - property.md`
- **Gist:** ParticleEmitter.LightEmission blends from normal to additive and affects live particles at once.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.2
- **How:** Hit cores ≤ 0.35 at transparency ≥ 0.2; sun core and dark rims 0, so nothing sums to white.
- **Check:** QA-VFX-06

### L09-0245 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LightInfluence - property.md`
- **Gist:** ParticleEmitter.LightInfluence sets how much scene light colours particles, 0 to 1.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** 0 on the sun, flares and bright rings; 0.4 on ringDark so the dark twin sits in scene light.
- **Check:** QA-VFX-07

### L09-0246 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LocalTransparencyModifier - property.md`
- **Gist:** ParticleEmitter.LocalTransparencyModifier is a client-only transparency multiplier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the whole cut is client-local already.
- **Check:** —

### L09-0247 · FX-SUN
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\LockedToPart - property.md`
- **Gist:** ParticleEmitter.LockedToPart makes live particles move rigidly with their parent.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324 (kind sky); C4 §2.4
- **How:** true only for the three sun layers, so they ride the sky carrier placed at camera + Ŝ·300 each frame; every other row is world-space.
- **Check:** QA-CAM-10

### L09-0248 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Orientation - property.md`
- **Gist:** ParticleEmitter.Orientation sets camera-facing or velocity-aligned particle quads.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** FacingCamera for cores, rings and dust; VelocityPerpendicular for ringAcross; VelocityParallel for sparks and grains.
- **Check:** QA-VIS-02

### L09-0249 · FX-SLOW, FX-WIND
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Rate - property.md`
- **Gist:** ParticleEmitter.Rate is particles per second while enabled; changing it does not touch live particles.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §1.5 rule 2, open question 1
- **How:** Rates are authored per τ-second. If G1 shows TimeScale does not slow emission, FX writes Rate × TimeScale every frame, or the slow window holds ten times the particles.
- **Check:** QA-VFX-04, QA-VFX-09

### L09-0250 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Rotation - property.md`
- **Gist:** ParticleEmitter.Rotation is the start rotation range in degrees.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** {0, 360} on rings and flares so repeated stacks never look stamped.
- **Check:** QA-VIS-02

### L09-0251 · FX-BOOM, FX-CRASH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\RotSpeed - property.md`
- **Gist:** ParticleEmitter.RotSpeed is the angular speed range, chosen at emission.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** {−90, 90} and {−120, 120} deg/s on dust puffs; it runs in particle time, so it slows with TimeScale.
- **Check:** QA-VFX-09

### L09-0252 · FX-BOOM, FX-CLASH
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Shape - property.md`
- **Gist:** ParticleEmitter.Shape sets box, sphere, cylinder or disc emission.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324
- **How:** Sphere, Disc and Box rows (L09-0041).
- **Check:** QA-VFX-08

### L09-0253 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ShapePartial - property.md`
- **Gist:** ParticleEmitter.ShapePartial shapes cones, ring discs and partial spheres.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not set; full shapes only.
- **Check:** —

### L09-0254 · FX-BOOM, FX-ROAR
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ShapeStyle - property.md`
- **Gist:** ParticleEmitter.ShapeStyle sets volume or surface emission.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324
- **How:** Surface and Volume rows (L09-0043).
- **Check:** QA-VIS-02

### L09-0255 · FX-SUN, FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Size - property.md`
- **Gist:** ParticleEmitter.Size is a lifetime NumberSequence that applies to all live particles.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §2.4, §9.1
- **How:** Because changes reach live particles, FX-SUN's per-shot size keys (0.85–1.15 on real t) resize the 30 s sun particles in place.
- **Check:** QA-CAM-10

### L09-0256 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Speed - property.md`
- **Gist:** ParticleEmitter.Speed is the launch speed range along the emission direction.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** e.g. 95–125 for the dome shell, 30–48 for disc sparks, 0 for sun and flares; negative speeds unused.
- **Check:** QA-VFX-03

### L09-0257 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\SpreadAngle - property.md`
- **Gist:** ParticleEmitter.SpreadAngle is the random spread around the emission direction.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1, open question 6
- **How:** {35, 35} and {40, 40} on dust; {90, 0} on the fallback vertical fan if Disc fans fail G1.
- **Check:** QA-VFX-08

### L09-0258 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Texture - property.md`
- **Gist:** ParticleEmitter.Texture is the particle image.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.3
- **How:** Only the 13 bank ids (VFXTextures181 and 165 plus the vignette); comic and red textures banned.
- **Check:** QA-VFX-01

### L09-0259 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\TextureContent - property.md`
- **Gist:** ParticleEmitter.TextureContent is the Content-typed twin of Texture.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0258.
- **Check:** —

### L09-0260 · FX-SLOW
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\TimeScale - property.md`
- **Gist:** ParticleEmitter.TimeScale runs the effect from normal speed (1) to frozen (0).
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §1.5; C7 (C.Rate, C.HoldAt)
- **How:** Set to C.Rate(t): 1, smootherstep to 0.1 over 6.40–6.60, 0.1 to 8.50, back by 8.75, 0.05 inside each hold; written on change only; FX-SUN exempt.
- **Check:** QA-VFX-09, QA-VFX-03

### L09-0261 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\Transparency - property.md`
- **Gist:** ParticleEmitter.Transparency is a lifetime NumberSequence on all live particles.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §3.8, §8.6
- **How:** ringFadeAbove rewrites a ring's sequence to ≥ 0.75 beyond u*; ReducedFlashes adds 0.2 to flares and 0.15 to rings.
- **Check:** QA-VFX-02, QA-VFX-06

### L09-0262 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\VelocityInheritance - property.md`
- **Gist:** ParticleEmitter.VelocityInheritance passes a share of the parent part's velocity to new particles.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §1.4
- **How:** Must stay 0: carriers are anchored and CFrame-driven, and C4 forbids particles inheriting motion; set explicitly in PRESETS, not left to a Forge default.
- **Check:** QA-VFX-08

### L09-0263 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\VelocitySpread - property.md`
- **Gist:** ParticleEmitter.VelocitySpread is the deprecated spread angle.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — superseded by SpreadAngle (L09-0257).
- **Check:** —

### L09-0264 · FX-*
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\WindAffectsDrag - property.md`
- **Gist:** ParticleEmitter.WindAffectsDrag lets particles follow Workspace.GlobalWind when Drag is above 0.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastFX324; C4 §4.3
- **How:** Must be false on every row with Drag, so the map's global wind cannot push our dust; FX-WIND is authored.
- **Check:** QA-VFX-03

### L09-0265 · FX-CLASH, FX-BOOM
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ParticleEmitter\ZOffset - property.md`
- **Gist:** ParticleEmitter.ZOffset shifts render depth in studs without changing screen size.
- **Verdict:** APPLIED
- **Applies to:** BeastFX324; C4 §9.1
- **How:** −0.5 on flareCore and flareRays, so the flare sits behind the ring stack.
- **Check:** QA-VIS-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect

### L09-0266 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\DecayTime - property.md`
- **Gist:** ReverbSoundEffect.DecayTime sets echo fade time, 0.1–20 s.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0027).
- **Check:** —

### L09-0267 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\Diffusion - property.md`
- **Gist:** ReverbSoundEffect.Diffusion sets how blended the echoes are.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0027).
- **Check:** —

### L09-0268 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\DryLevel - property.md`
- **Gist:** ReverbSoundEffect.DryLevel sets the original signal level.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0027).
- **Check:** —

### L09-0269 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\ReverbSoundEffect\WetLevel - property.md`
- **Gist:** ReverbSoundEffect.WetLevel sets the echo level.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no reverb (L09-0027).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService

### L09-0270 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToRenderStep - method.md`
- **Gist:** RunService:BindToRenderStep binds a client function into PreRender at an integer priority; camera controls run at 200.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateClient101; BeastDirector324; C7 §1.2
- **How:** UltimateClient101's existing "UltimateDirector101" binding at Camera + 20 runs the director after the camera controls, so its CFrame wins. The director adds no binding of its own.
- **Check:** QA-FPS-01, QA-LIF-02

### L09-0271 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\BindToSimulation - method.md`
- **Gist:** RunService:BindToSimulation runs a function at a fixed frequency.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no fixed-step simulation; everything is a function of t and τ.
- **Check:** —

### L09-0272 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\GetPredictionStatus - method.md`
- **Gist:** RunService:GetPredictionStatus reports server-authority prediction state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no predicted instances.
- **Check:** —

### L09-0273 · B5, K-06
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Heartbeat - event.md`
- **Gist:** RunService.Heartbeat fires every frame after physics with the frame delta.
- **Verdict:** CONSTRAINT
- **Applies to:** UltimateService101 (unchanged); C7 §5.9
- **How:** Damage lands on the first server Heartbeat with elapsed ≥ 9.30, so the hit is at most one server frame late; the probe window is [9.30, 9.45].
- **Check:** QA-DMG-01

### L09-0274 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsClient - method.md`
- **Gist:** RunService:IsClient reports a client context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the director is client-only by construction.
- **Check:** —

### L09-0275 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsEdit - method.md`
- **Gist:** RunService:IsEdit reports Edit mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the harness gates on IsStudio plus attributes (L09-0280).
- **Check:** —

### L09-0276 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsResimulating - method.md`
- **Gist:** RunService:IsResimulating reports a server-authority resimulation step.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no prediction.
- **Check:** —

### L09-0277 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsRunMode - method.md`
- **Gist:** RunService:IsRunMode reports a Studio Run playtest.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not checked; agents never start playtests.
- **Check:** —

### L09-0278 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsRunning - method.md`
- **Gist:** RunService:IsRunning reports whether the simulation runs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not checked.
- **Check:** —

### L09-0279 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsServer - method.md`
- **Gist:** RunService:IsServer reports a server context.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not checked in 324 modules.
- **Check:** —

### L09-0280 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\IsStudio - method.md`
- **Gist:** RunService:IsStudio reports whether code runs in Studio.
- **Verdict:** APPLIED
- **Applies to:** BeastDirector324; QA324; C7 §5
- **How:** The QA summary line needs IsStudio and BeastQA324 = true; the effects-off gate BeastQA324FX is Studio-only.
- **Check:** QA-VIS-01, QA-PERF-01

### L09-0281 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Misprediction - event.md`
- **Gist:** RunService.Misprediction fires when prediction diverges from server state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no prediction.
- **Check:** —

### L09-0282 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Pause - method.md`
- **Gist:** RunService:Pause pauses the simulation; plugin security.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — plugin-only; agents never start, pause or stop playtests.
- **Check:** —

### L09-0283 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PostSimulation - event.md`
- **Gist:** RunService.PostSimulation fires after physics each frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no physics-driven motion; doubles are anchored.
- **Check:** —

### L09-0284 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreRender - event.md`
- **Gist:** RunService.PreRender fires before each frame renders; it replaces RenderStepped.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — BindToRenderStep binds into it (L09-0270).
- **Check:** —

### L09-0285 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\PreSimulation - event.md`
- **Gist:** RunService.PreSimulation fires before physics each frame.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no physics-driven motion.
- **Check:** —

### L09-0286 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\RenderStepped - event.md`
- **Gist:** RunService.RenderStepped is superseded by PreRender.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0270.
- **Check:** —

### L09-0287 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Reset - method.md`
- **Gist:** RunService:Reset is a deprecated plugin reset to a run waypoint.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated, plugin-only.
- **Check:** —

### L09-0288 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Rollback - event.md`
- **Gist:** RunService.Rollback fires after rolling back mispredicted state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no prediction.
- **Check:** —

### L09-0289 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Run - method.md`
- **Gist:** RunService:Run starts the simulation; plugin security.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0282.
- **Check:** —

### L09-0290 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\RunState - property.md`
- **Gist:** RunService.RunState reports or, with plugin security, sets the run state.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0282.
- **Check:** —

### L09-0291 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\SetPredictionMode - method.md`
- **Gist:** RunService:SetPredictionMode sets an instance's prediction mode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no prediction.
- **Check:** —

### L09-0292 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Stepped - event.md`
- **Gist:** RunService.Stepped is superseded by PreSimulation.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0285.
- **Check:** —

### L09-0293 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\Stop - method.md`
- **Gist:** RunService:Stop stops the simulation without restoring state; plugin security.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0282.
- **Check:** —

### L09-0294 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\RunService\UnbindFromRenderStep - method.md`
- **Gist:** RunService:UnbindFromRenderStep removes a named render binding.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the binding belongs to UltimateClient101, unchanged except its V132N row.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky

### L09-0295 · FX-SUN, S02, S04
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\CelestialBodiesShown - property.md`
- **Gist:** Sky.CelestialBodiesShown hides sun, moon and stars regardless of other Sky properties.
- **Verdict:** APPLIED
- **Applies to:** BeastStage324 (BeastSky324); C4 §2.4–2.5; C7 F4
- **How:** false: the white stock disc never shows and FX-SUN is the only sun. G1 records whether SunRays still render.
- **Check:** QA-VFX-06, G1 log

### L09-0296 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonAngularSize - property.md`
- **Gist:** Sky.MoonAngularSize sets the moon's apparent size, 0–60 degrees.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — celestial bodies hidden (L09-0295).
- **Check:** —

### L09-0297 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonTextureContent - property.md`
- **Gist:** Sky.MoonTextureContent is the moon image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — hidden; no moons without a filed 281 Sky (C4 §2.5).
- **Check:** —

### L09-0298 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\MoonTextureId - property.md`
- **Gist:** Sky.MoonTextureId is the moon texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0297.
- **Check:** —

### L09-0299 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxBackContent - property.md`
- **Gist:** Sky.SkyboxBackContent is the back face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0300 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxBk - property.md`
- **Gist:** Sky.SkyboxBk is the back face texture id, default the stock sky.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — BeastSky324 keeps the stock faces; the 281 faces were never uploaded and nothing is uploaded now (C7 F4).
- **Check:** —

### L09-0301 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxDn - property.md`
- **Gist:** Sky.SkyboxDn is the bottom face texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — stock faces kept (L09-0300).
- **Check:** —

### L09-0302 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxDownContent - property.md`
- **Gist:** Sky.SkyboxDownContent is the bottom face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0303 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxFrontContent - property.md`
- **Gist:** Sky.SkyboxFrontContent is the front face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0304 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxFt - property.md`
- **Gist:** Sky.SkyboxFt is the front face texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0305 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxLeftContent - property.md`
- **Gist:** Sky.SkyboxLeftContent is the left face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0306 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxLf - property.md`
- **Gist:** Sky.SkyboxLf is the left face texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0307 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxOrientation - property.md`
- **Gist:** Sky.SkyboxOrientation rotates the skybox faces, Y first, then X and Z.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — the stock faces need no rotation; haze and FX-SUN carry the look.
- **Check:** —

### L09-0308 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxRightContent - property.md`
- **Gist:** Sky.SkyboxRightContent is the right face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0309 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxRt - property.md`
- **Gist:** Sky.SkyboxRt is the right face texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0310 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxUp - property.md`
- **Gist:** Sky.SkyboxUp is the top face texture id.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0311 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SkyboxUpContent - property.md`
- **Gist:** Sky.SkyboxUpContent is the top face image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0300.
- **Check:** —

### L09-0312 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunAngularSize - property.md`
- **Gist:** Sky.SunAngularSize sets the stock sun's apparent size, default 21, clamped 0–60.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — C7 writes the default 21, but the disc is hidden (L09-0295); the visible sun is FX-SUN at 2.4°.
- **Check:** —

### L09-0313 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunTextureContent - property.md`
- **Gist:** Sky.SunTextureContent is the stock sun image as Content.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — hidden; FX-SUN replaces it.
- **Check:** —

### L09-0314 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sky\SunTextureId - property.md`
- **Gist:** Sky.SunTextureId is the stock sun texture id, default a white disc.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0313.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound

### L09-0315 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\DidLoop - event.md`
- **Gist:** Sound.DidLoop fires each time a Sound loops, with a loop count.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — bed levels are pure functions of t; loop events are not used.
- **Check:** —

### L09-0316 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\EmitterSize - property.md`
- **Gist:** Sound.EmitterSize is the deprecated near-attenuation distance for 3D Sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated and 3D-only; our sounds are 2D.
- **Check:** —

### L09-0317 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Ended - event.md`
- **Gist:** Sound.Ended fires when playback completes; never for looped Sounds or after Stop.
- **Verdict:** CONSTRAINT
- **Applies to:** CinemaAudio264; C5 §1.3, §10.6
- **How:** One-shots are destroyed on Ended with a 12 s fallback; looped beds never fire it, so only the folder's Destroy removes them.
- **Check:** QA-LIF-02, QA-LIF-03

### L09-0318 · S00, B0
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsLoaded - property.md`
- **Gist:** Sound.IsLoaded is true once the asset is downloaded and ready.
- **Verdict:** REFERENCE
- **Applies to:** CinemaAudio264; C5 R-D4
- **How:** Proposal for C8: the Play summary logs IsLoaded of the 0.05 sting and both VO files at Attach, to prove R-D4's early preload worked.
- **Check:** QA-AUD-04

### L09-0319 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsPaused - property.md`
- **Gist:** Sound.IsPaused is a read-only not-playing flag.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing pauses.
- **Check:** —

### L09-0320 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\IsPlaying - property.md`
- **Gist:** Sound.IsPlaying is a read-only playing flag.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0334.
- **Check:** —

### L09-0321 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Loaded - event.md`
- **Gist:** Sound.Loaded fires when the asset loads.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0318.
- **Check:** —

### L09-0322 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Looped - property.md`
- **Gist:** Sound.Looped repeats a Sound when it ends.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 beds; C5 §1.3, §3.1
- **How:** All 33 beds are looped, with level vol × fade-in × fade-out on t.
- **Check:** QA-AUD-03

### L09-0323 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\LoopRegion - property.md`
- **Gist:** Sound.LoopRegion sets loop start and end within the playback region.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — whole-file loops only.
- **Check:** —

### L09-0324 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\MaxDistance - property.md`
- **Gist:** Sound.MaxDistance is the deprecated 3D audible distance.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — deprecated, 3D only.
- **Check:** —

### L09-0325 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\MinDistance - property.md`
- **Gist:** Sound.MinDistance is the deprecated name of EmitterSize.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0316.
- **Check:** —

### L09-0326 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Pause - method.md`
- **Gist:** Sound:Pause pauses playback without resetting position.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — holds freeze bodies, not sound (C5 §1.5).
- **Check:** —

### L09-0327 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Pitch - property.md`
- **Gist:** Sound.Pitch is the deprecated name of PlaybackSpeed.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0332.
- **Check:** —

### L09-0328 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Play - method.md`
- **Gist:** Sound:Play plays from the last scripted TimePosition and sets Playing.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 with Q.Beast324; C5 §7
- **How:** Each cue is one new Sound played on the first frame with t ≥ its time (94 one-shot starts; at most 16 in 9.00–10.00).
- **Check:** QA-AUD-04

### L09-0329 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackLoudness - property.md`
- **Gist:** Sound.PlaybackLoudness reads current output amplitude, 0–1000.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — QA-AUD-03 checks bed levels by Volume; loudness is not probed.
- **Check:** —

### L09-0330 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackRegion - property.md`
- **Gist:** Sound.PlaybackRegion sets start and stop times inside the file.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — it could trim the clash tail (C5 §5.5), but CinemaAudio264 is unchanged.
- **Check:** —

### L09-0331 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackRegionsEnabled - property.md`
- **Gist:** Sound.PlaybackRegionsEnabled enables PlaybackRegion and LoopRegion.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0330.
- **Check:** —

### L09-0332 · FX-SLOW, S04
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlaybackSpeed - property.md`
- **Gist:** Sound.PlaybackSpeed sets speed and pitch together; not replicated.
- **Verdict:** APPLIED
- **Applies to:** CinemaCues264.Q.Beast324; C5 §4.2
- **How:** Slow beds use staged speeds (windBuild 0.55 → 0.40 → 0.25, drone 0.45 → 0.32 → 0.20), never rate 0.1; `each` cues get ±4.8 % pitch spread.
- **Check:** QA-AUD-03, QA-AUD-04

### L09-0333 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Played - event.md`
- **Gist:** Sound.Played fires when Play is called.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not used.
- **Check:** —

### L09-0334 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Playing - property.md`
- **Gist:** Sound.Playing is the replicated, writable playing state.
- **Verdict:** APPLIED
- **Applies to:** QA324; C5 §11.1
- **How:** The interrupt probes read it: no Sound plays one frame after Destroy at 1.0, 6.5, 8.99, 9.31 and 13.0.
- **Check:** QA-LIF-03

### L09-0335 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\PlayOnRemove - property.md`
- **Gist:** Sound.PlayOnRemove plays a Sound when it or an ancestor is removed.
- **Verdict:** CONSTRAINT
- **Applies to:** CinemaAudio264; C5 §10.6
- **How:** Must stay false on every cue: Destroy on interrupt must be instant silence, not a burst of every live sound.
- **Check:** QA-LIF-03

### L09-0336 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Resume - method.md`
- **Gist:** Sound:Resume resumes a paused Sound.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — nothing pauses.
- **Check:** —

### L09-0337 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMaxDistance - property.md`
- **Gist:** Sound.RollOffMaxDistance is the furthest a positional Sound is audible.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — all sounds are 2D (L09-0032).
- **Check:** —

### L09-0338 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMinDistance - property.md`
- **Gist:** Sound.RollOffMinDistance is where positional attenuation starts.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0337.
- **Check:** —

### L09-0339 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\RollOffMode - property.md`
- **Gist:** Sound.RollOffMode picks the positional attenuation curve.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0337.
- **Check:** —

### L09-0340 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\SoundId - property.md`
- **Gist:** Sound.SoundId is the audio asset's content id.
- **Verdict:** APPLIED
- **Applies to:** CinemaCues264.Q.Beast324; C5 §2, §8
- **How:** Only rbxassetid ids from the 36-sound bank or existing VO attributes; no uploads and no voice-clone audio (2026-10-22 bans).
- **Check:** QA-AUD-01, QA-CON-05

### L09-0341 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Stop - method.md`
- **Gist:** Sound:Stop stops playback and resets TimePosition to 0.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — beds end by level and teardown destroys the folder.
- **Check:** —

### L09-0342 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Stopped - event.md`
- **Gist:** Sound.Stopped fires after Stop, not on Destroy.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0341.
- **Check:** —

### L09-0343 · S05, S08
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\TimeLength - property.md`
- **Gist:** Sound.TimeLength is the file length in seconds, 0 until loaded.
- **Verdict:** REFERENCE
- **Applies to:** C5 §5.5, §6.3
- **How:** Proposal for C5: Phase C logs TimeLength of the library clips whose tails matter (the clash tail into the dry beat, the roar tail under the line).
- **Check:** QA-AUD-03

### L09-0344 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\TimePosition - property.md`
- **Gist:** Sound.TimePosition is playback progress, advancing at PlaybackSpeed per second, seekable.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — CinemaAudio264 never seeks; a late start skips older one-shots (QA-NET-01).
- **Check:** —

### L09-0345 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Sound\Volume - property.md`
- **Gist:** Sound.Volume is 0–10 (default 0.5), scaled at playback by its SoundGroup.
- **Verdict:** APPLIED
- **Applies to:** CinemaCues264.Q.Beast324; C5 §3.3, §10.1
- **How:** Each row's vol; bed level = vol × fades; beds forced to 0 in the hush [9.18, 9.30).
- **Check:** QA-AUD-03

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundEffect

### L09-0346 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundEffect\Priority - property.md`
- **Gist:** SoundEffect.Priority orders several effects on one target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0033.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundGroup

### L09-0347 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundGroup\Volume - property.md`
- **Gist:** SoundGroup.Volume multiplies member Sounds, 0–10.
- **Verdict:** APPLIED
- **Applies to:** CinemaAudio264 (CinemaSfx264); C5 §10.2
- **How:** The sfx group drops to 0.7 while a line plays (14.65–17.73), a 3.1 dB dip.
- **Check:** QA-AUD-02

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService

### L09-0348 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\AcousticSimulationEnabled - property.md`
- **Gist:** SoundService.AcousticSimulationEnabled toggles occlusion and diffraction for audio emitters.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — new audio API emitters unused.
- **Check:** —

### L09-0349 · global
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\AmbientReverb - property.md`
- **Gist:** SoundService.AmbientReverb applies an FMOD reverb preset to every Sound in the experience.
- **Verdict:** CONSTRAINT
- **Applies to:** CinemaAudio264; C5 §11.2
- **How:** Our 2D cues inherit the place's preset and the stage does not save it. Default: leave it; the listening pass records the value (open question 6).
- **Check:** C5 §11.2 listening pass

### L09-0350 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\CharacterSoundsUseNewApi - property.md`
- **Gist:** SoundService.CharacterSoundsUseNewApi picks the system for default character sounds.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — CinematicActors104 strips Sounds from the doubles.
- **Check:** —

### L09-0351 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DefaultListenerLocation - property.md`
- **Gist:** SoundService.DefaultListenerLocation places a default AudioListener.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — plugin security; new audio API.
- **Check:** —

### L09-0352 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DistanceFactor - property.md`
- **Gist:** SoundService.DistanceFactor sets studs per metre for Doppler.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no positional sounds.
- **Check:** —

### L09-0353 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\DopplerScale - property.md`
- **Gist:** SoundService.DopplerScale sets the strength of Doppler pitch shift.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0352.
- **Check:** —

### L09-0354 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\GetListener - method.md`
- **Gist:** SoundService:GetListener returns the listener type and target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — 2D sounds ignore the listener.
- **Check:** —

### L09-0355 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\GetMixerTime - method.md`
- **Gist:** SoundService:GetMixerTime returns a sample-accurate audio clock for scheduling.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — cues fire on the frame (QA-AUD-04, within one frame); CinemaAudio264 is unchanged.
- **Check:** —

### L09-0356 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerCFrame - property.md`
- **Gist:** SoundService.ListenerCFrame is the listener pose for the CFrame listener type.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0354.
- **Check:** —

### L09-0357 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerObject - property.md`
- **Gist:** SoundService.ListenerObject is the listener instance for object listener types.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0354.
- **Check:** —

### L09-0358 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\ListenerType - property.md`
- **Gist:** SoundService.ListenerType sets where 3D Sounds are heard from.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0354.
- **Check:** —

### L09-0359 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\PlayLocalSound - method.md`
- **Gist:** SoundService:PlayLocalSound plays a local copy of a Sound.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — CinemaAudio264 plays its own client Sounds.
- **Check:** —

### L09-0360 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\RespectFilteringEnabled - property.md`
- **Gist:** SoundService.RespectFilteringEnabled keeps client-started playback from replicating.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — our Sounds are client-created and never replicate.
- **Check:** —

### L09-0361 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\RolloffScale - property.md`
- **Gist:** SoundService.RolloffScale sets how fast positional Sounds attenuate.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0352.
- **Check:** —

### L09-0362 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\SetListener - method.md`
- **Gist:** SoundService:SetListener sets the listener type and target.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0354.
- **Check:** —

### L09-0363 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SoundService\VolumetricAudio - property.md`
- **Gist:** SoundService.VolumetricAudio lets part-parented Sounds emit throughout the part.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — no part-parented Sounds.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio

### L09-0364 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Current Line Highlight Color - property.md`
- **Gist:** Studio setting for the script editor's current-line highlight colour.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference matched on "Highlight".
- **Check:** —

### L09-0365 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Highlight Current Line - property.md`
- **Gist:** Studio setting toggling the script editor's current-line highlight.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference.
- **Check:** —

### L09-0366 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Studio\Highlight Occurances - property.md`
- **Gist:** Studio setting highlighting other occurrences of the word under the cursor.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — editor preference.
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SunRaysEffect

### L09-0367 · S02, S04
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SunRaysEffect\Intensity - property.md`
- **Gist:** SunRaysEffect.Intensity sets the rays' opacity.
- **Verdict:** CONSTRAINT
- **Applies to:** BeastStage324; C4 §2.5
- **How:** CinemaRays132 stays at its own 0.05; never raised and never written, so restore has nothing to undo.
- **Check:** QA-VFX-06

### L09-0368 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\SunRaysEffect\Spread - property.md`
- **Gist:** SunRaysEffect.Spread sets how wide the rays spread, 0–1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — not written (L09-0367).
- **Check:** —

## 08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail

### L09-0369 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Attachment0 - property.md`
- **Gist:** Trail.Attachment0 is one of the two points whose motion a Trail records into segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-API — NOT used: C4 §1.1 creates no Trail instances (323 R-47; this cut needs no limb smear).
- **Check:** —

### L09-0370 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Attachment1 - property.md`
- **Gist:** Trail.Attachment1 is the second recorded point of a Trail.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — see L09-0369.
- **Check:** —

### L09-0371 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Brightness - property.md`
- **Gist:** Trail.Brightness scales light emitted when LightInfluence is below 1.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0372 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Clear - method.md`
- **Gist:** Trail:Clear removes all existing trail segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0373 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Color - property.md`
- **Gist:** Trail.Color is a ColorSequence over a trail's length.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0374 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Enabled - property.md`
- **Gist:** Trail.Enabled starts or stops drawing new segments.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0375 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Lifetime - property.md`
- **Gist:** Trail.Lifetime sets segment life, 0.01–20 s.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0376 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LightEmission - property.md`
- **Gist:** Trail.LightEmission blends trail colour normally or additively.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0377 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LightInfluence - property.md`
- **Gist:** Trail.LightInfluence sets scene-light influence on the trail.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0378 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\LocalTransparencyModifier - property.md`
- **Gist:** Trail.LocalTransparencyModifier is a client-only transparency multiplier.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0379 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\MaxLength - property.md`
- **Gist:** Trail.MaxLength caps trail length in studs.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0380 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\MinLength - property.md`
- **Gist:** Trail.MinLength sets the movement needed before a new segment.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0381 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Texture - property.md`
- **Gist:** Trail.Texture is the trail image.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0382 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureContent - property.md`
- **Gist:** Trail.TextureContent is the Content-typed trail image.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0383 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureLength - property.md`
- **Gist:** Trail.TextureLength sets texture length per TextureMode.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0384 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\TextureMode - property.md`
- **Gist:** Trail.TextureMode sets how the trail texture scales and repeats.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0385 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\Transparency - property.md`
- **Gist:** Trail.Transparency is a NumberSequence over segment life.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

### L09-0386 · —
- **Path:** `08 Scripting and APIs\Capability Library\Roblox Symbols\Symbols\classes\Trail\WidthScale - property.md`
- **Gist:** Trail.WidthScale scales trail width over its lifetime.
- **Verdict:** NOT-APPLICABLE
- **Applies to:** —
- **How:** Reason: NA-DUPLICATE — no Trails (L09-0369).
- **Check:** —

## Verdict counts

Entries written: 386 of 386 (L09-0001 … L09-0386, batch order, paths checked against `batch_09.txt` after every 100).

| Verdict | Count |
|---|---|
| APPLIED | 93 |
| CONSTRAINT | 26 |
| REFERENCE | 17 |
| SUPERSEDED | 0 |
| NOT-APPLICABLE | 250 (NA-API 171, NA-DUPLICATE 79) |
| **Total** | **386** |

The engine constraints that matter most for 324: `ParticleEmitter.TimeScale` and `Rate` (L09-0260, L09-0249: emission under slow motion), `Camera.Focus` (L09-0135: the PointLights render only near it), `ContentProvider:PreloadAsync` (L09-0168: yields, skips SurfaceAppearance), stacking of map post effects (L09-0013, L09-0015), `Lighting:GetSunDirection` with the linked `ClockTime`/`GeographicLatitude`/`TimeOfDay` (L09-0022, L09-0213, L09-0225), `VelocityInheritance` and `WindAffectsDrag` (L09-0262, L09-0264), `Sound.Ended` and `PlayOnRemove` at teardown (L09-0317, L09-0335), the Motor6D/AnimationConstraint switch (L09-0024), and `NearPlaneZ` for the S04 rocks (L09-0147).

## Open questions for the lead

1. **Map post effects stack with ours** (L09-0013, L09-0015, L09-0037). BloomEffect and ColorCorrectionEffect instances compose, so a map bloom lowers our effective 1.4 threshold and a map grade shifts our real-t keys. *Default:* leave the map's effects as found (as 323 did with `CinemaRays132`); the director logs every enabled map BloomEffect/ColorCorrectionEffect at `new()`, and QA-VFX-06 (zebra) must pass with them present. If it fails, park the map's bloom by reference like the map Atmosphere.
2. **`PreloadAsync` and C7's `want` list** (L09-0168). The reference says SurfaceAppearance is not preloaded and the call yields. *Default:* drop SurfaceAppearances from `want` (a silent no-op; their textures still stream), keep MeshParts, Decals and Textures, and run the preload at module load or in a spawned thread so `new()` stays ≤ 60 ms (QA-PERF-01).
3. **Motor6D superseded by AnimationConstraint** (L09-0024). If AvatarJointUpgrade is enabled in this place, the doubles' body joints may not be Motor6Ds. *Default:* G1 lists the joint classes on both doubles; MaceGrip135F (made by Pack135F) is still found; any other mismatch is reported under FOUND, and the mace falls back to hidden mode per C7 §2.9. `CinematicActors104` is not edited.
4. **Map scripts that write Lighting** (L09-0217). A day/night or zone script reacting to `LightingChanged` or rewriting `ClockTime` would move the sun off the G1 gate mid-cut. *Default:* G1 searches the place for such writers; none expected; if one exists, `BeastStage324` re-applies LOOK whenever `LightingChanged` fires during the cut.
5. **TimeScale and emission** (L09-0249, L09-0260; C4 open question 1). *Default:* as C4: G1 counts births per τ; if `TimeScale` does not slow `Rate` emission, FX writes `Rate × TimeScale` every frame.
6. **`SoundService.AmbientReverb`** (L09-0349) applies to every Sound, including our 2D cues, and is not saved. *Default:* leave it; the Phase C listening pass records the place's value and flags it only if the dry beat after 9.30 is smeared.
7. **Explicit particle defaults** (L09-0262, L09-0264). *Default:* `VelocityInheritance = 0` and `WindAffectsDrag = false` are written explicitly in every PRESET, because Forge-previewed values may carry other defaults (C4 §1.7).
8. **`Camera.FieldOfViewMode`** (L09-0134). The cut assumes Vertical. *Default:* the director reads it at `new()` and logs a non-Vertical value under FOUND; it does not write or save it.
