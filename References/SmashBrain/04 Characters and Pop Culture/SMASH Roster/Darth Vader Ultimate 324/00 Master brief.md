---
title: "Darth Vader Ultimate 324 — 00 Master brief"
tags: [darth-vader, ultimate, cutscene, brief, update-324]
date: 2026-10-24
status: phase-a-brief
implementation: false
---

# 00 Master brief — "THE HALLWAY" (324)

Related: [01 Chapter plan](01%20Chapter%20plan.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [Darth Vader](../Darth%20Vader.md) · [Stormtrooper](../Stormtrooper.md) · precedents [Spider-Man Ultimate 323](../Spider-Man%20Ultimate%20323/00%20Master%20brief.md) and [Battle Beast Ultimate 324](../Battle%20Beast%20Ultimate%20324/00%20Master%20brief.md)

## 0. How to use this document

This brief is the contract every chapter writer, ledger writer and the Phase C builder works from. It locks the story, the geography, the event table, the screen direction, the module list, the spec-format deltas and the acceptance ids. Chapters add numbers and detail; they may not change a **locked (L)** item. A chapter that needs a locked value changed writes the request in its "Conflicts and open questions" section; reconciliation (04) decides, and the build sheet (05) wins over everything.

Ids used everywhere: shots **S00–S12** (sub-shots S10a/S10b etc. are allowed inside a shot's window), beats **B0–B7**, contacts **K-01…K-12**, deflections **D1–D5**, troopers **T1–T5**, crates **C1–C2**, effects **FX-***, cues **AU-***, QA ids **QA-xxx-nn** (section 10). Coordinates are in the **hall space H** (section 4.1) unless marked W (world).

## 1. The request and the governing rules

### 1.1 Owner request (verbatim, 2026-10-24)

> "Make the cutscene and make sure to use EVERYTHING in the obsidian vault to perfect it, use the research, the knowledge, each note, deploy the professional subagents and make sure to include something like this iconic clash, deploy really cool cinematic effects like just in rogue one. The aura that iradiates off of vader in that movie is just insane, chilling. Make sure its just like his hallway scene."

**The lead's reading.** The reference is the *Rogue One* hallway: a dark corridor; the red blade igniting in the black; his silhouette and breathing under flickering emergency light; an unstoppable, deliberate advance through resistance (bolts deflected by the blade, one defender pinned to the ceiling with the Force, a Force push, saber strikes); the chilling, overwhelming aura. "Something like this iconic clash" is read as **one signature confrontation with the opponent** inside that advance: the opponent's desperate leaping attack, stopped dead in mid-air by Vader's raised hand, the red blade between them (section 3.2, beat B5). The cut adapts the scene to our game; it does not copy the film shot for shot (the Vader research dossier says the same).

### 1.2 Owner rules that bind this cut (`99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`)

1. Never save or publish. Remind the owner: **Ctrl+S, then Publish.** Back up every edited script as `ServerStorage.UltimateBackups/<Name>_pre324y`. Only change what was asked.
2. **No gore, no blood, no dismemberment, no wounds.** Implied violence only: sparks, smoke, light, sound, bodies knocked down or out of frame. The saber never visibly cuts through a body; at contact it throws sparks and light off armour, costume and the floor.
3. **No uploads** of any kind (images, meshes, sounds, voices, animations). Existing ids and assets only: the `CinemaCues264` bank, existing `HeroVO_DarthVader_*` attributes, `VFXTextures181`, `Vader264Assets`, `DarthVader189Assets` (solid props only), `BlenderAssetLibrary086`, `rbxasset://` built-ins.
4. **Effects are spatial non-mesh 3D** (2026-10-17): ParticleEmitters, Beams and flipbooks with real 3D origins, depth and direction. Solid things (the hilt, the corridor, crates, the door) are props and stay meshes or parts. The saber **blade** is light, so it is built from Beams plus a light, not from the 264/189 blade meshes. **No saber motion trails** (`SaberTrailPolicy133`: saber trails are off; no `Trail` instances, no swept arc sheets).
5. Colours match the element: blade red (255, 40, 34) with a pale-red core, never white; emergency strobes deep red; bolts hot orange-red; Force effects dark and low-alpha. **No blinding white, no heavy bloom, nothing that blocks the screen.** Bloom threshold ≥ 1.25.
6. **Strikes are snappy (4–8 frames)** with real reactions; hit-stops instead of slow motion inside the fight; **slow motion is deliberate and brief** (one window, section 8.2). No dead holds (his walk always carries breath, cape and hum), no twitches or pops, planted feet never slide, big moves get anticipation and settle time, never several actions in a blink.
7. R6 craft: crouches tuck the thigh into the torso (no splits); kicks are whole-body ([R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)). Rigid-R6-compatible mechanics only.
8. Movie letterbox (10 % top and bottom), subtitles plain white (only while a real voice line plays), HUD hidden, no comic treatment.
9. Reference-first: read the relevant vault knowledge **and inspect actual matching media** before authoring; keep receipts ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).
10. Tools: Eclipse Animator for animation review, VFX Forge for effect presets (authoring only, values typed into our modules), Blender only for justified interchange (none expected).
11. Moderation: no harm words in any text a player can read (no "kill", "die", "blood"); no text on textures.
12. Only G abilities stun or knock down in gameplay; a cutscene is presentation and changes no gameplay rule.

### 1.3 Constraints from the lead

- **Studio is staged.** All research, ledgers, chapters and offline authoring happen with no Studio calls. Phase C starts only when main says "go". At most two Studio agents; never start or stop Play; while Studio is in Play only `get_studio_state` about every 2 min; no game-wide `GetDescendants`; no uploads; never save or publish.
- **Reuse the 323 engine and QA harness** (`SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`, `ActorsShim323`; offline copies in `RobloxGames/Pending323/spider323/src/`). New 324 modules are **copies with the smallest diff**, never edits of the 323 files. Where Battle Beast 324's C7 already solved a generalisation (rate map, `clock = "real"`, static spaces), copy that solution rather than inventing another.
- **Do not collide with Battle Beast 324** (another agent, same day): our names all carry `Vader…324` or a `V` suffix (`QA324V`, `ActorsShim324V`); our origin, folders and attributes differ (section 9.1). Both cutscenes edit the same five shared scripts (`UltimateConfig101`, `UltimateClient101`, `CinemaCues264`, `AssetStreaming310`, `Cutscenes324`): **our edits are exact-string insertions applied to the source as read at install time, never a full-source overwrite from a staged copy**, each re-read and compile-checked after the write.
- **Do not edit** Vader's ability kit (another agent is upgrading his saber throw, choke and G now: `ServerScriptService.DarthVader`, his Motion/Duel/kit modules), `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323`, or any v120/v264 Vader module. Reading them as data is fine.
- Asset folders go in `ServerStorage.OnDemand310` following the `AssetStreaming310` pattern; spec data too (`AssetStreaming310.Data322`).
- Wire to Vader's ultimate: `UltimateConfig101` (a `-- 324y` block, kill switch attribute **`Vader324 = false`** skips it and v264 plays exactly as today), `UltimateClient101` (`V132N.DarthVader = {"VaderDirector324","VaderDirector264","VaderDirector120"}`), and `ReplicatedStorage.SpiderCombat.Cutscenes324` (add his director in that module's format so the owner badge shows CUTSCENE).

## 2. What exists today (offline facts; Phase C verifies in Studio)

- **Darth Vader** (`DarthVader`, colour 255/69/62, "FORCE JUGGERNAUT"; walk 12, sprint 18): kit X Force Choke, C Saber Throw, V Saber Charge, G Debris Crush (legacy kit, `ServerScriptService.DarthVader`). His costume carries a saber model (`VaderSaber/Blade`) and a cape; `CinematicActors104` (310 filter) hides the costume weapon on **the caster's double of its own cutscene** when `UltimateClient101` registers caster + hero, so our director supplies its own hilt and blade.
- **Ultimate history.** v120 "THE HALLWAY" (33.4 s, starship corridor, jammed door, crew, pin, push, run-through, choke; `VaderDirector120`, `VaderStage120` with a part-built corridor) and v264 "DARK LORD" (40 s reactor shaft duel; live: `V132N.DarthVader = {"VaderDirector264","VaderDirector120"}`; `retime("DarthVader", 40, 32.0)` in `UltimateConfig101`). v264's known faults: glow shells read as a tube, a 1-frame blade graze at 33.03, a translucent helmet-like set object. 324 replaces v264 as the first director; both older directors stay as fallbacks.
- **Reusable set and props (no upload):**
  - `VaderStage120._buildHall` builds a complete starship corridor from Parts in its own frame (floor top y −3, ceiling 11, inner walls x ±8, z −36…53; ribs every 4 studs, recessed wall panels, ceiling light panels with SurfaceLights that can die one by one, eight red emergency lamps with PointLights alternating walls at z −18…38, a hazard-striped bulkhead at z 17.2, a wall console at x −7.3, z 19.7, the jammed blast door with leaves at z ≈ 43.9 and a lit vestibule beyond, a door-crack light spill, a rotating beacon). **This is our hallway** (section 4.2), re-hosted in a new stage module.
  - `ServerStorage.OnDemand310.Vader264Assets`: `Reactor` (41 mesh groups: Panels, PanelCavity, WallLights, Ribs, Doors, Vents, Ceiling, Pipes…) and `FX` (22: `DV264_Hilt`, Blade, Debris1–6, SparkBurst, SteamBurst, WallPanel1–4…). Solid pieces (Hilt, Debris, Vents, PanelCavity, WallPanel) may dress the corridor; **mesh effects (Blade, BladeTrail, ForcePushWave, ChokeGlow, SparkBurst, SteamBurst, ImpactFlash, Cape meshes) are not used.**
  - `DarthVader189Assets` (9 mesh effects: BoltCore/Glow, DeflectBurst, ForceRing, SaberCore/Glow, Scorch/ScorchGlow, WallDent): only `WallDent` and `Scorch` (solid decals-as-geometry on the door/wall) may be used, as props; the rest are mesh VFX and are not used.
  - `ServerStorage.BlenderAssetLibrary086.Vader_SaberHilt`: alternative hilt mesh.
  - `StarterPlayer.StarterCharacter` (a generic R6 rig) and `ServerStorage.WardrobeTemplates089.Stormtrooper` (a dressed set): sources for the background troopers (section 7.5).
- **How ultimates pick the opponent:** every v132+ director is built from the server payload `{caster, target, id}`; `CinematicActors104.new(payload.target)` clones **the actual hit character** into a double (Spider-Man 323, Battle Beast 324, Invincible 279 all do this). The server owns timing, protection and the one damage event (`DamageAt`).
- **Audio:** the `CinemaCues264` bank has no lightsaber, no breathing (`B.saber = nil`, `B.vaderBreath = nil`, noted gaps since 2026-10-16); v264 approximated the saber with `hum`/`zap`/`arc`/`discharge`. Vader **does** have voiced lines now (batch 4, 2026-10-21): `HeroVO_DarthVader_Spawn` "This battle will be quick work.", `_Spawn_2` "I sense a disturbance in the Force. I sense defiance.", `_Hit`, `_Kill`, `_Ability1` "Feel the power of the dark side.", `_Ability2` "There is no safe distance from me." These are existing uploads and may be reused (owner decision 2026-10-22); **no new voice uploads.**
- **The 323 engine** is a data-driven composer: root segments (keys, ballistic, hang, transfer…), body layers (clip, keys, noise) with masks and blends, constraints (plant, hand, strike, look) in two passes, target-scale solving (0.8–2.65), camera rigs (keys, follow, orbit) with shake/DOF/FOV, a grade track, hit-stop holds, FX rows and a full Edit-mode QA harness. It is Spider-specific only in names, the train integrator and some constants. Battle Beast 324 adds a rate map and `clock = "real"` shots.

## 3. Creative concept

### 3.1 Logline

The last defenders hold a jammed blast door at the end of a starship corridor. The lights die bank by bank. In the dark there is only breathing, then a red blade ignites. Darth Vader walks through their fire, turns their bolts aside, pins one to the ceiling, hurls the rest away with a gesture, stops the opponent's leaping attack dead in the air, throws them down the hall, walks on, and ends it with one heavy stroke. The blade goes out. Breathing in the dark.

### 3.2 The idea

The whole cut is built on **one engine: dread → inevitability.** The audience (the hit player) starts in the defenders' position at the door, looking into the dark; the scene withholds Vader, then reveals him only through the light he brings; after that every beat is a demonstration that resistance does not change his pace.

- **Withhold (B1–B2):** POV of the defenders; lights die toward the lens; red strobes; breathing before any image of him; the ignition is the reveal.
- **Advance (B3–B4):** his walk never stops for the fire; the deflections are economical; the Force pin and push show power without effort (small gestures, large consequences: the dossier's "a small hand movement precedes the object response").
- **The clash (B5):** the opponent, the last real fighter, charges and leaps; time slows as the red light falls across their face; a raised palm stops them dead in mid-air one blade-length away (the iconic image of the cut); a flick throws them down the hall.
- **Consequence (B6):** the opponent tries to rise; he walks on, out of strobing haze, breathing; nothing hurries him.
- **The stroke and the dark (B7):** one heavy two-handed strike (sparks, no gore), then the blade retracts and the scene returns to the darkness it came from.

### 3.3 Who is the opponent (decision, L)

**The opponent is the actual target** (`payload.target`), as in every other ultimate: damage lands on that player, so the victim must recognise themselves, and their costume (cape, armour, weapon) is kept. The opponent is cast as **the last defender at the door**, the only fighter in the corridor who attacks Vader. The background defenders T1–T5 are anonymous silhouettes (section 7.5), never the target and never a second player.

### 3.4 Length: 25.00 s (argued)

The film sequence is about a minute; ours must carry its five ideas (dark, ignition, advance through fire, Force, the clash and the stroke) at game pace. 25 s gives 4.0 s of withholding and reveal, 3.8 s of fire and deflection, 2.4 s of Force pin and push, 3.0 s for the clash, 4.4 s for the throw and the inevitable walk, 1.8 s for the stroke and 5.7 s for the final image and return. v264 ran 40 s and diluted the menace; the owner's 2026-10-19 rule ("do not replace careful direction with longer duration") argues for the shorter cut. **DamageAt = 19.30** (real).

### 3.5 Tone, colour, light and THE AURA

Near-black steel corridor; the only lights after the blackout are (1) the red emergency strobes, (2) the blade, (3) the cold white spill through the door crack behind the defenders, (4) muzzle flashes and bolts. Vader is never fully lit: he is a silhouette with a **red rim from the blade** and strobe-lit edges. The aura is a designed, measurable layer (C4 owns the numbers):

| Aura layer | What it is | Owner |
|---|---|---|
| FX-AURA-HAZE | Dark volumetric haze off his body and cape: slow, low-alpha, near-black particles rising and spreading 1–3 studs, lit red by the blade (LightInfluence), denser at his feet (ground mist he walks out of) | C4 |
| FX-AURA-RIM | The blade's PointLight (red, flickering ±12 % at irregular 7–11 Hz) plus one rim light behind him in reveal shots | C4 |
| FX-AURA-FLICKER | Strobes and the blade light interfering; strobe banks fail and recover irregularly near him | C4 |
| AU-HUM / AU-BREATH | A low saber hum bed that rises with proximity; breathing (bank approximation, C5) on a fixed rhythm (in 1.2 s, out 1.6 s) that never yields to the action | C5 |
| CAM-PRESSURE | Slight camera pressure whenever he is in frame: slow push-ins, a 0.15° drift, a sub-perceptual breath dolly synced to AU-BREATH, FOV narrowing 2–4 % across his shots; never handheld wobble | C1 |
| GRADE-PRESSURE | ColorCorrection contrast up, saturation down, a −0.02 brightness dip on each exhale while he is close | C4 |

### 3.6 References (chapter C6 owns the breakdowns)

| Id | Reference | What it gives |
|---|---|---|
| M1 | *Rogue One* hallway (owner's request; description and memory mode only: the vault has no file of it) | Darkness, ignition reveal, red emergency light, deflections, ceiling pin, push, the walk, the aura |
| M2 | The Tantive IV corridor samples in the vault (`90 Research Archive/Campaigns/Intensive Research 2026-10-15/Studies/Stormtrooper corridor staging and blaster readability.md`, its Evidence sheets and local video `zg7mHDRg5WY`) | Corridor geometry, defenders on alternating sides, narrow red bolts, haze reveals, attention lines |
| M3 | The Vader research dossier (`04 Characters and Pop Culture/Quality Expansion/Characters/Darth Vader.md`) and the Rogue One stunt-method interview it cites | Heavy swings, economical gestures, stable helmet focal shape, cause-then-response Force timing, ending on a composed stance |
| M4 | The "Disorder" action-cinematography studies (`01 Cutscenes/Cinematic Atlas/Action cinematography studies/Disorder - …`): hand gesture to environmental threat; weapon ownership vs colour; rotating view without losing the duel behind a cape; change of power | The pin/push gesture grammar; the S08 slow-motion orbit; the final change of power |
| M5 | Maul performance and weapon contact study; v264's previs and fluidity report (`Blender/Vader264/anim/previs/`) | Saber contact staging; what failed (tube-like glow, grazes) |
| M6 | Owner-liked VFX clips and the quality-bar references (`91 Shared References/Reference Collections/VFX and cinematic research library.md`, `91 Shared References/Reference Collections/Cutscene and VFX references.md`, Wydkendrixk) | Layered dark-and-red effects, brief releases, quick dissipation; strong camera, dramatic ending |

## 4. World and geography

### 4.1 Coordinate spaces (L)

- **O = `CFrame.new(-90000, 1600, -90000)`** (world, unrotated). Spider 323 uses (90000, 1600, −90000) and Battle Beast 324 (−90000, 1600, 90000); G1 confirms that nothing else is placed within 400 studs of O.
- **H (hall space)** = O. **Floor top y = 0, ceiling underside y = 14, inner walls x = ±8, the corridor runs along z from −36 (dark end) to the blast door face at z ≈ 43.0** (leaves centred z 43.9) and the lit vestibule beyond (z 45–53). H equals the v120 hall frame raised by 3 studs: `H = Hall120 * CFrame.new(0, 3, 0)`, i.e. every v120 builder y gains +3 (the stage builds with `frames.hall = O * CFrame.new(0, 3, 0)` and the unmodified v120 offsets).
- **Vader advances toward +z. The defenders and the door are at +z.** A camera on the −x side looking +x has screen-right = +z: on every lateral shot **Vader travels screen left → right, the defenders' fire and the opponent's charge travel right → left, the throw travels left → right.** The camera stays on the −x half for lateral shots (the 180° line is the corridor axis x = 0). Axis shots (looking along ±z) are neutral and are allowed at S01, S02, S10a and S12.

### 4.2 The set (L unless marked F)

Built by `VaderStage324` from the v120 hall builder (copied code, H offsets) plus additions:

| Thing | H | Notes |
|---|---|---|
| Corridor shell, ribs, wall panels, pipes, rails | x ±8, y 0–14, z −36…53 | v120 code; ribs every 4 studs |
| Ceiling light panels P1… | z −32…42 every 4, y 13.63 | Die in banks during S01 (section 8.3) |
| Emergency lamps E1–E8 | z −18, −10, −2, 6, 14, 22, 30, 38; alternating x = −7.86 / +7.86; y 10.2 | Red strobes (C4 pattern) |
| Bulkhead | z 17.2 | Frames S06/S07; hazard stripes |
| Wall console | x −7.3, z 19.7 | Dressing (v120 used it for a throw; we do not) |
| Crates C1, C2 (new, parts) | C1 (−5.3, 0, 31.0) size (2.4, 2.6, 2.0); C2 (5.3, 0, 26.0) size (2.4, 2.4, 2.0) | Defenders' cover; dark grey Metal, no text (F ± 0.5) |
| Blast door, leaves, jambs, lintel | z 43.0–44.8 | Jammed: a 0.6-stud crack lets cold white light spill (v120 `spill`) |
| Vestibule | z 45–53 | Lit cold white behind the door crack (backlight for S01) |
| Dressing from `Vader264Assets` | C4/C7 decide | Optional: Vents, PanelCavity, WallPanel1–4, Debris on the floor; no mesh effects |

The camera-safe volume is the corridor interior: x within ±7.4, y 0.4–13.4, z −35…42.6 (C1 checks every lens key against the parts with ≥ 0.6 clearance).

### 4.3 Key points (L unless marked F)

| Point | H | Meaning |
|---|---|---|
| **TG0** | (0.6, 0, 39.0) | The opponent's start, back to the door, facing −z (F ± 0.5) |
| **V0** | (0, 0, 2.0) | Vader's ignition mark (F ± 1.5 in z) |
| **VA** | (0, 0, 11.5) | Where his first walk stops (pin and push from here and from VB) (F ± 1) |
| **VB** | (0, 0, 13.4) | His stance for the push and the catch (F ± 0.5) |
| **KC** | (0.3, 3.2, 18.6) | The opponent's root at the Force catch (K-01) (F ± 0.6) |
| **TL** | (0.6, 0, 30.0) | The opponent's landing after the throw; rest at (0.6, 0, 31.0) after a declared skid (F ± 1) |
| **VS** | (0, 0, 26.9) | Vader's strike stance (F ± 0.6; C2/C3 solve from the blade reach and the opponent's scale) |
| T1 / T2 | (−5.3, 0, 32.8) kneel / (5.2, 0, 27.8) kneel | Behind C1 / C2, firing |
| T3 | (−2.4, 0, 15.5) | Front-line defender, pinned to the ceiling (back at y 14) |
| T4 / T5 | (2.6, 0, 19.0) / (−3.0, 0, 21.0) | Standing, firing; Force-pushed to (4.6, 0, 27.0) / (−5.0, 0, 26.5) |

### 4.4 Light (act-wide; C4 owns the numbers)

The corridor is **dark**: Lighting `Ambient`/`OutdoorAmbient` near black (≤ 20, 18, 22), `ExposureCompensation` from C4 (≤ 0), no sky visible, `Atmosphere` density for haze depth, no sun. Light sources: ceiling panels (cold blue-white, die during S01), emergency lamps (red strobes), the door spill (cold white, through the crack, backlights the defenders), the blade (red PointLight with flicker), muzzle flashes, the hit flash. **Budget: at most 8 dynamic lights alive at once, at most 3 of them ours as FX lights (blade, one muzzle/bolt light, one impact light); shadows only on the door spill.** Lighting, Atmosphere, Sky, post effects and the map's sky are saved and restored exactly as in 323. Characters must not glow (2026-10-10 rule): no Highlight on actors.

## 5. Beat sheet (real time)

| Beat | Real t | What happens | Purpose |
|---|---|---|---|
| B0 | 0.00–0.30 | Black; sting | Clean start; readiness |
| B1 | 0.30–3.30 | From behind the opponent at the door: the defenders aim down the corridor into the dark; the ceiling panels die bank by bank toward the lens (1.10, 1.50, 1.90, 2.30, 2.70); red strobes start (2.50); first breath (2.80) | Withhold; the victim's POV; dread |
| B2 | 3.30–6.40 | Blackness and breathing; the blade ignites far down the hall (4.30) and lights a silhouette; close on the mask lit red from below, haze curling off him; a slow head turn (5.60) | The reveal; the aura |
| B3 | 6.40–10.20 | The defenders open fire (6.45); he walks (steps every 0.75 s) and turns five bolts aside with economical blade moves (D1–D5); D3 rebounds into C2 and T2 drops behind it (8.05) | Unstoppable advance through fire |
| B4 | 10.20–12.60 | Left hand rises; T3 is yanked up and pinned to the ceiling (10.55); he walks beneath; T4 and T5 fire, a palm thrust (11.80) hurls them down the hall into the walls; T3 drops behind him out of focus (12.20) | Force power without effort |
| B5 | 12.60–14.10 | The opponent charges from the door (12.25) and leaps (12.75); slow motion (12.85–13.90) as red light crosses their face; **the raised palm stops them dead in mid-air at 14.05 (K-01, the iconic clash, hit-stop 3)**, the blade held across between them | The iconic clash |
| B6 | 14.10–18.40 | The opponent hangs, straining (14.10–14.60); a flick throws them down the hall (14.65), they hit the floor at TL (15.00) and skid; they try to rise (16.20); he walks on out of strobing haze (steps 15.30…18.30), breathing | Inevitability |
| B7 | 18.40–25.00 | Two-handed overhead wind-up (18.45–19.18), **the stroke (19.18–19.30), K-05 contact = DamageAt 19.30, hit-stop 4**: sparks, warm-red flash, the opponent collapses; final image: his silhouette in the strobing hall; the blade retracts (22.80) and the dark returns; cover 24.30, restore 24.60, end 25.00 | The stroke and the dark |

## 6. Shot list (real-time boundaries; chapter C1 owns lens values)

Rig names are the composer's (`keys`, `follow`, `orbit`, `black`). "Clock real" means the shot's camera keys run on real t while the bodies run on τ (needed for the slow-motion orbit; section 8).

### S00 — Black (0.00–0.30)
Lens parked at S01's first key. Sting at 0.05.

### S01 — Last Light (0.30–3.30) · M1, M2
Low over-the-shoulder from behind the opponent at the door (lens near (1.6, 3.6, 41.6), looking −z down the corridor): the defenders in the foreground and mid-ground aim into the dark; the ceiling panels die bank by bank from the far end toward the lens; red strobes take over; the cold spill from the door crack rims the opponent and the defenders. A very slow push-in (CAM-PRESSURE begins with sound, before he is seen). Neutral axis shot. FOV 52 → 48.

### S02 — Ignition (3.30–4.90) · M1
The black hall seen from the defenders' line (lens near (−1.2, 3.0, 24), long lens ~30–34°, looking −z at V0): nothing but strobe edges and breathing; at 4.30 the blade ignites (grows in 0.18 s) and the red light reveals the silhouette, mask, cape and the haze at his feet. The ignition sits at the frame's centre third. Neutral axis shot.

### S03 — The Mask (4.90–6.40) · M1, M3
Close and low on Vader (−x side, 3/4 front), lit only by the blade from below and a strobe rim: the haze curls off his shoulders; a slow tilt from the blade to the mask; the head turns toward the defenders at 5.60 (the dossier's "small head turn precedes action"). FOV narrows 2 % over the shot (pressure).

### S04 — Fire (6.40–8.50) · M2
From behind the defenders (lens low behind T4/T5 on the −x half, looking −z down the lane): bolts leave the muzzles and streak away from the lens into the dark toward him; each deflection flares red at the blade far down the hall; he grows in frame step by step. D3's rebound comes back toward the lens into C2 and T2 drops (sparks).

### S05 — Unbroken Stride (8.50–10.20) · M3, M4
Lateral low tracking on the −x side (lens about 5 studs off his left, waist height, moving +z with him at his pace): D4 and D5 are turned aside with short wrist-led blade moves, the walk never breaks; the strobes sweep across him. Screen direction: he moves left → right, bolts arrive right → left.

### S06 — The Pin (10.20–11.40) · M4
Low behind Vader's left shoulder looking up and forward: his left hand rises; T3 is lifted off the floor and slammed up against the ceiling (10.55) with a dark ripple and ceiling dust; Vader walks forward beneath the pinned body (the lens tilts up to keep T3's silhouette against the ceiling lights' remains).

### S07 — The Push (11.40–12.60) · M4
Wide lateral (−x side, lens near (−6.6, 2.6, 13), looking +x/+z): T4 and T5 fire; the palm thrust (11.80) sends a visible distortion wave down the hall (low-alpha ripples, ColorCorrection/Blur pulse); both are thrown back along +z into the side walls; in the far background the opponent breaks from the door and charges (12.25). T3 falls behind him (12.20), out of focus.

### S08 — The Clash (12.60–14.10) · M1, M4 · clock real
Slow motion. The lens orbits on real t (about 50° of azimuth on the −x half, low, ~3–6 studs from the pair) while the opponent's leap barely progresses; red blade light slides across the opponent's face and costume; Vader's palm rises into frame. At 14.05 the opponent stops dead one blade-length from him (K-01; hit-stop 3): a dark ring bursts outward from the palm, dust lifts off the floor, a ColorCorrection pulse. The frame at 14.05 is the **clash frame** (QA-CAM-10): the opponent upper-right, suspended; Vader lower-left, palm forward; the blade a red diagonal between them.

### S09 — Thrown (14.10–15.60)
Closer, from the −x side at the opponent's height: the opponent strains in the air (Force hold, micro tremor ≤ 2°); the palm turns and flicks (14.65); the opponent is flung down the hall (left → right), hits the floor at TL (15.00) and skids. FOV punch on the throw.

### S10 — Inevitable (15.60–18.40) · M1, M3
Two sub-shots expected (C1 decides the split): S10a, low over the opponent's shoulder at TL looking −z: the opponent rises to a knee (16.20) as Vader walks out of the strobing haze toward the lens, breathing louder, the blade low; S10b, low frontal on Vader walking (CAM-PRESSURE at its strongest: a slow push-in, his silhouette growing, strobes sweeping his mask). Steps planted and heavy.

### S11 — The Stroke (18.40–20.20)
From the −x side, medium-wide so both full bodies read: the opponent raises a guard; Vader lifts the blade two-handed overhead (18.45–19.18, a held, readable wind-up), **the stroke falls in 7 frames (19.18–19.30), contact at 19.30 (K-05, DamageAt), hit-stop 4**: sparks off the opponent's chest and guard and the floor, a warm-red flash, FOV punch, directional shake. The opponent collapses (19.37–20.10).

### S12 — The Hallway (20.20–25.00) · M1
The final image: low and wide from near the door (lens near (2.4, 1.6, 40.4) looking −z): Vader stands over the fallen opponent, a silhouette in strobing red haze, blade low, the defenders down at the sides. He breathes (20.60, 22.40). The blade retracts (22.80–22.95); only the strobes remain; the last strobe pulse (23.60) outlines him; then the dark. Cover starts 24.30 (black by 24.60), restore under black at 24.60, fade up to gameplay by 25.00.

## 7. Choreography spine

### 7.1 Both principal bodies over time (H; τ = body clock, section 8)

| Real t | Vader | Opponent |
|---|---|---|
| 0.30–4.30 | Standing at V0 in the dark (off-screen or silhouette), breathing layer | At TG0 in a guard facing −z, breathing hard, small weight shifts (≤ 2° noise), head scanning |
| 4.30–6.40 | Ignition (right hand), blade low and forward; head turn at 5.60 | Recoils half a step (4.40), guard tightens |
| 6.40–10.20 | Walk V0 → VA, steps 6.70, 7.45, 8.20, 8.95, 9.70 (F ± 0.05); deflections D1 6.95, D2 7.30, D3 7.90, D4 9.15, D5 9.55 | Holds at the door, flinches at the D3 rebound |
| 10.20–12.60 | Left hand pin (raise 10.30, pin 10.55, hold, release 12.20); step 10.95 to VB; push wind 11.55, **push 11.80**; blade held low-guard throughout | Charge starts 12.25 (two strides) |
| 12.60–14.10 | Turns square to the charge; blade rises to a high guard across his body; left palm rises (13.70–14.05) | Leap from (0.4, 0, 33.5) at 12.75 (ballistic, apex ≈ 4.5 above the floor), strike cocked; **K-01 at 14.05: stopped dead at KC** |
| 14.10–15.60 | Holds the palm (tremor of effort ≤ 2°); turn-and-flick 14.65 | Suspended strain, then thrown along +z, lands at TL 15.00, skids to rest 15.35 |
| 15.30–18.40 | Walks VB → VS: steps 15.30, 16.05, 16.80, 17.55, 18.30 (F ± 0.05), blade low and trailing | On the floor, rises to one knee 16.20–16.90, facing −z |
| 18.40–20.20 | Two-handed overhead wind-up 18.45–19.18, **stroke 19.18–19.30, contact 19.30**, hold 4, recovery to 19.80 (blade ends low, tip near the floor) | Raises a guard 18.60; **K-05 reaction** at 19.30; collapses to the floor 19.37–20.10 |
| 20.20–25.00 | Stands at VS, breathing; head lowers to the opponent then rises toward the lens (21.40); blade retracts 22.80 | Down, still except one weak breath (≥ 21.0) (alive, beaten; no gore) |

### 7.2 Arcs (must travel on a clean curve; QA-ANI-14)

The opponent's leap (ballistic in τ, gCine 60), the throw (ballistic with declared drag; skid on landing), T3's lift to the ceiling (a fast eased arc, then pinned), T4/T5's push flights (ballistic, side-wall contacts, declared skids), the bolts (straight lines in τ), the blade (rigid with the hilt; the tip never passes through his own body or cape).

### 7.3 Contact ledger (master list; chapter C3 owns the numbers)

| Id | Real t | Witness → target | Tolerance |
|---|---|---|---|
| K-01 | **14.05 (hold 3)** | **Force catch**: the opponent's root frozen at KC; their striking fist ≥ 1.0 from the blade and ≥ 2.0 from his palm (no physical contact) | every frame 14.05–14.65: root ≤ 0.05 drift plus the declared tremor |
| D1–D5 | 6.95, 7.30, 7.90, 9.15, 9.55 | Bolt path meets the blade segment (hilt + 0.6 … tip) | ≤ 0.15 at the deflection frame; the outgoing bolt starts at that point |
| K-02 | 8.05 | D3's rebound hits C2's top edge; T2 drops behind it | spark origin on the crate surface ≤ 0.1 |
| K-03 | 10.55–12.20 | T3's back on the ceiling (y 14) | ≤ 0.1 gap, ≤ 0.05 penetration |
| K-04 | 12.05 / 12.10 | T4 and T5 hit the side walls (x ±8) | ≤ 0.1 penetration; then fall and lie |
| K-05 | **19.30 (hold 4)** | The blade's mid segment crosses the opponent's chest/guard witness (Torso (0, 0.4, −0.5) at scale s) | ≤ 0.2 at the contact frame; **the blade never penetrates the body more than 0.25 and never exits the far side** |
| K-06 | 15.00–15.35 | The opponent's back and hip land at TL, declared skid 1.0 along +z | lands, ≤ 0.1 penetration |
| K-07 | all walk steps | Vader's sole plants (≥ 3 frames each, no slide) | ≤ 0.05/frame, ≤ 0.10 total |
| K-08 | 0.30–12.25 | The opponent's sole plants at TG0 (weight shifts only) | hold |
| K-09 | 12.25–12.75 | The opponent's charge strides and take-off | hold per plant, lift |
| K-10 | 16.20–19.30 | The opponent's knee and foot on the floor while rising | hold |
| K-11 | all | T1–T5 plants while firing, kneeling, standing | hold |
| K-12 | 19.37–25.00 | The opponent's body resting on the floor after the collapse | ≤ 0.1 penetration, no sliding |

### 7.4 Signature poses (style anchors; C2/C3 own the numbers)

Vader: `V_DARK_STAND` (weight centred, head level, hands low), `V_IGNITE` (right forearm forward, hilt low, blade angled down-forward), `V_WALK_LOW` (blade low on the right, tip trailing, shoulders square, the helmet a stable focal shape), `V_DEFLECT_HIGH`, `V_DEFLECT_LOW`, `V_DEFLECT_ACROSS` (wrist-led, small, the elbow stays near the body), `V_PIN` (left arm raised, palm up and open toward T3, fingers spread), `V_PUSH` (left palm thrust forward, weight onto the front foot, no torso twist past 25°), `V_GUARD_HIGH` (blade diagonal across his body), `V_CATCH` (left palm forward at shoulder height, right blade held back across), `V_FLICK`, `V_WINDUP` (both hands on the hilt above the right shoulder, the blade back over his head), `V_STROKE_END` (blade low across, weight forward, knees bent), `V_FINAL` (blade low at his right, chest up, head level). Opponent: `TG_GUARD`, `TG_CHARGE`, `TG_LEAP_STRIKE` (striking arm cocked, legs trailing), `TG_CAUGHT` (the leap pose frozen with a back-arched strain), `TG_THROWN`, `TG_DOWN`, `TG_KNEEL_RISE`, `TG_GUARD_LOW`, `TG_STRUCK`, `TG_COLLAPSED`. Troopers: `TR_AIM_STAND`, `TR_AIM_KNEEL`, `TR_FLINCH`, `TR_PINNED`, `TR_THROWN`, `TR_DOWN`.

### 7.5 The background defenders (T1–T5)

Generic R6 rigs (a clone of `StarterPlayer.StarterCharacter`, or the closest generic R6 the place keeps; C7 decides), stripped of accessories and dressed by the stage in a dark rebel-trooper palette (dark grey tunic, darker legs, a simple helmet shape from Parts, a blaster from existing parts or an existing non-uploaded blaster mesh). They read as **silhouettes** against the door spill and strobes; their faces are never framed. They are not players, not the target and take no damage. They never die on screen: they are knocked down behind cover, pinned, pushed into walls and lie still in the dark. No new uploads.

## 8. Event table (authoritative)

### 8.1 Clocks

- **Real t** (server clock, 0–25.00): cuts, audio, subtitles, fade, flash, shake, letterbox, strobes and the S08 slow-motion orbit run on real t.
- **τ (body clock)**: bodies (Vader, the opponent, T1–T5), bolts, ballistic physics, body-space effects and particle `TimeScale` run on τ. τ advances at the rate r(t) of section 8.2 and stops during hit-stop holds. `C.Tau(t)` and `C.TauToReal(τ)` are exact inverses outside holds.

### 8.2 Slow motion and hit-stops (L)

| Item | Real t | Rate | τ at the end |
|---|---|---|---|
| Real speed | 0.00–12.85 | 1 | 12.8500 |
| Ramp in (smootherstep) | 12.85–13.00 | 1 → 0.2 | 12.9400 |
| Slow | 13.00–13.70 | 0.2 | 13.0800 |
| Ramp out (smootherstep) | 13.70–13.90 | 0.2 → 1 | 13.2000 |
| Real speed | 13.90–14.05 | 1 | 13.3500 |
| **Hold K-01** (3 frames) | 14.0500–14.1000 | 0 | 13.3500 |
| Real speed | 14.10–19.30 | 1 | 18.5500 (= t − 0.75) |
| **Hold K-05** (4 frames) | 19.3000–19.3667 | 0 | 18.5500 |
| Real speed | 19.3667–25.00 | 1 | 24.1833 (= t − 0.8167) |

No catch-up after holds. The only slow motion is 12.85–13.90 (1.05 s, 0.70 s at full slow): deliberate and brief.

### 8.3 Events (real t; L = locked, F± = may move within)

| Event | Real t | Lock |
|---|---|---|
| start / sting / fadeUp | 0.00 / 0.05 / 0.30 | L / L / F+0.70 (readiness) |
| cut S01 | 0.30 | L |
| panelsDie1…5 | 1.10, 1.50, 1.90, 2.30, 2.70 | F±0.10 |
| strobesOn | 2.50 | F±0.10 |
| breath1 (in) | 2.80 | F±0.10 |
| cut S02 | 3.30 | L |
| **ignite** | **4.30** | **L** |
| cut S03 | 4.90 | L |
| headTurn | 5.60 | F±0.10 |
| cut S04 | 6.40 | L |
| fireOpen | 6.45 | F±0.05 |
| steps (Vader) | 6.70, 7.45, 8.20, 8.95, 9.70 | F±0.05 |
| D1 / D2 / D3 / D4 / D5 | 6.95 / 7.30 / 7.90 / 9.15 / 9.55 | F±0.05 |
| T2down (K-02) | 8.05 | F±0.05 |
| cut S05 | 8.50 | L |
| cut S06 | 10.20 | L |
| pinRaise / **pin** (K-03) | 10.30 / **10.55** | F±0.05 / L |
| step | 10.95 | F±0.05 |
| cut S07 | 11.40 | L |
| pushWind / **push** | 11.55 / **11.80** | F±0.05 / L |
| T4wall / T5wall (K-04) | 12.05 / 12.10 | F±0.05 |
| T3drop | 12.20 | F±0.10 |
| oppCharge | 12.25 | F±0.05 |
| cut S08 | 12.60 | L |
| oppLeap | 12.75 | F±0.03 |
| slowIn / slowFull / slowOut / realtime | 12.85 / 13.00 / 13.70 / 13.90 | L |
| **catch (K-01, hold 3)** | **14.05** | **L** |
| cut S09 | 14.10 | L |
| **throw** | **14.65** | **L** |
| oppLand (K-06) / oppRest | 15.00 / 15.35 | F±0.05 |
| steps (Vader) | 15.30, 16.05, 16.80, 17.55, 18.30 | F±0.05 |
| cut S10 (S10a/S10b split by C1) | 15.60 | L |
| oppKneel | 16.20–16.90 | F±0.10 |
| cut S11 | 18.40 | L |
| windUp / strokeStart | 18.45 / 19.18 | F±0.05 / L |
| **stroke = K-05 = DamageAt = ImpactAt (hold 4)** | **19.30** | **L** |
| oppCollapse | 19.37–20.10 | F±0.05 |
| cut S12 | 20.20 | L |
| breath (final) | 20.60, 22.40 | F±0.10 |
| headRise | 21.40 | F±0.10 |
| **deactivate** | **22.80** | **L** |
| lastStrobe | 23.60 | F±0.10 |
| returnCover / restore under black / end | 24.30 / 24.60 / 25.00 | L |

Damage: **one** event at 19.30 (`DamageAt = ImpactAt = 19.30`). K-01 deals nothing.

## 9. Technical architecture

### 9.1 What to create and what to modify

**Create** (copies of the 323 modules with the smallest diff; chapter C7 lists every line that differs; reuse Battle Beast 324's generalisations where they exist):

| Instance | From | Purpose |
|---|---|---|
| `RS.SpiderCombat.VaderChoreography324` | `SpiderChoreography323` (+ BB 324 rate map / clock real) | Composer: data `VaderData324`; constants 25.0 / 19.30; the τ rate map (8.2); the static `hall` space H replacing `train`/`city`; camera `clock = "real"`; actors `vader`, `target` **plus extras `t1…t5`** (same evaluator; keys, layers, plants; no strikes) |
| `RS.SpiderCombat.VaderStage324` | `SpiderStage323` + `VaderStage120._buildHall` | Builds the hall at O (v120 code, H offsets), crates, dressing; light panels and strobe lamps exposed as handles; the troopers' rigs; readiness; stand-ins; light save/restore; hides other players |
| `RS.SpiderCombat.VaderFX324` | `SpiderFX323U` (webs removed) | Non-mesh effects (C4): blade (Beams + light), ignition, aura, strobes, bolts, deflections, Force ripples (pin, push, catch, hold, throw), sparks, dust, haze, final-image motes; screen pulses (ColorCorrection/Blur) |
| `RS.SpiderCombat.VaderDirector324` | `SpiderDirector323` | Participant director: lease, UI, grade, flash, DOF, letterbox, subtitles, readiness, watchdog, restore; preload; fallback (9.7); kill-switch aware |
| `SS.OnDemand310.VaderData324` (+ children `poses`, `vader`, `target`, `extras`, `camera`, `fx`) | `SpiderData323` layout | The spec |
| `SS.OnDemand310.Vader324Assets` | copies of existing parts (hilt, dressing) | Props only; no upload |
| `SS.VaderUltPreview324` (+ `QA324V`, `ActorsShim324V`) | `SpiderUltPreview323`, `QA323`, `ActorsShim323` | Edit harness and probes |
| `CinemaCues264.Q.Vader324` | new table | Audio (C5) |

**Modify** (each backed up first as `UltimateBackups/<Name>_pre324y`; exact-string insertion into the live source as read at install time):

| Instance | Change |
|---|---|
| `RS.SpiderCombat.UltimateConfig101` | Append a `-- 324y` block after every existing DarthVader write (including `retime("DarthVader", 40, 32.0)`): `Config.Heroes.DarthVader` gets `Name = "THE HALLWAY"`, `AuthoredDuration = Duration = 25.0`, `ImpactAt = DamageAt = 19.30`, `Timing = nil`, `Staging = nil`, clamp mappings; Range/aim/damage values kept from the current entry. **Kill switch:** `if script:GetAttribute("Vader324") ~= false then … end`. |
| `StarterPlayerScripts.UltimateClient101` | `V132N.DarthVader = {"VaderDirector324","VaderDirector264","VaderDirector120"}` |
| `RS.SpiderCombat.Cutscenes324` | Add Darth Vader with `VaderDirector324` following that module's existing format (read in Phase C) |
| `RS.SpiderCombat.CinemaCues264` | Add `Q.Vader324` |
| `RS.SpiderCombat.AssetStreaming310` | `Folders.DarthVader` gains `Vader324Assets` (and whatever `VaderStage324` needs); the DarthVader data list gains `VaderData324` first |

Nothing else changes: not `UltimateService101`, not `CinematicActors104`, not his kit, not other heroes, not any 323 or Battle Beast 324 module, not v120/v264.

### 9.2 Runtime flow

As 323 with the 324 names: server `Start` → `UltimateClient101` → `VaderDirector324.new(payload)` (participants only) → lease, stage at O, both doubles (`CinematicActors104.new`), the five trooper rigs, dress (hilt welded to his right hand, the blade built by FX; the opponent's costume kept), UI and post, `FX.new`, `CinemaAudio264.Attach(self, C.AudioView, Cues.Vader324)`, watchdog (25 + 4) → per frame: `τ = C.Tau(t)` → stage update (strobes, panels) → `C.Actor(name, τ)` for vader, target, t1…t5 → poses → `C.Camera(τ, t, flags)` → FX → grade/flash/letterbox/subtitles/fade → restore under black at 24.60.

### 9.3 The spec format (`VaderData324`): deltas from `SpiderData323`

Everything in Spider brief §9.3 holds (root segments, layers, constraints, camera rigs, fx rows), with these differences:

1. `version = 324, duration = 25.0, contact = 18.55` (τ of the damage frame; `contactReal = 19.30`).
2. `consts`: `origin = {-90000, 1600, -90000}`, the key points of 4.3, `gCine = 60`, the hall dimensions of 4.1.
3. **No `train` table.** One static space `hall` (H). `space = "train"`/`"city"` are not used.
4. `timeRate = { {0, 1}, {12.85, 1}, {13.00, 0.2, "smooth"}, {13.70, 0.2}, {13.90, 1, "smooth"} }` (real t → rate), plus `events.holds = { {14.05, 3}, {19.30, 4} }` (real t, frames).
5. Times: **body data in τ**; camera shots, cuts, audio, subtitles, strobes, flashes and shakes in real t. Chapters write real t in tables with the τ column and convert with 8.2; C7 publishes the conversion table.
6. Camera shot field `clock = "real"` (default `"tau"`).
7. Actors: `actors = { vader = …, target = …, t1 = …, …, t5 = … }`; extras use only `keys`/`ballistic` roots, `keys`/`noise` layers and `plant`/`look` constraints.
8. A `blade` track: `{ τ, on (0–1 length), hand }` (C2 owns); the hilt is welded; the blade line is evaluated from the hilt CFrame each frame (no separate path).
9. A `bolts` table (C3/C4): each bolt `{ id, from (muzzle witness of Tn), fireτ, speed, deflectτ, deflect point, outDir, endτ, end point }`; D1–D5 are rows here.

### 9.4 Clip libraries (already in the place)

`LocoPack322/<Walk>` legs may inform Vader's walk (his own "Vader walk" exists in `LocomotionMotion178` data; read-only), `MovePack323/<Jump|Land|Fall>` for the opponent's leap and landing, `HitPack323/<Heavy1|Heavy2|Middle|Downed|GetUp>` for reactions, `TacPack323/*` for the troopers' aim stances (read-only). Nothing is edited.

### 9.5 Pose convention

Identical to 323 (Spider brief §9.5): joint values in torso space applied as `C0rot⁻¹ · pose · C0rot`; facing −z: Root +X leans back, Root +Y turns to his own left; Shoulder/Hip +X swings the limb forward; Right Shoulder +Z raises the right arm sideways; Left Shoulder −Z raises the left arm sideways; Neck +X lifts the chin. **Note: in this cut the principal travel direction is +z; author in the actor's own facing frame (the root CFrame faces +z) so the convention holds.**

### 9.6 Actor sizes

- **Vader** may be a scaled avatar; G1 measures his double's scale `sV` (nominal 1.0, expected 1.0–1.25). Strides, blade reach and the strike stance VS are authored as functions of `sV` (⟂C7).
- **The opponent** can be any hero (0.8–2.65 scale range, 323's solver). K-01 and K-05 must land at every scale in {0.8, 1.0, 1.3, 1.6, 2.0}; above 2.0 they are reported (323's known limit).
- **Troopers**: generic R6 at 1.0.

### 9.7 Camera lease, readiness, fallbacks

As 323 and Battle Beast 324 (lease attribute `CameraLease324`, `Cinematic101Active`; black hold until the stage is ready, max 1.00 s; stand-ins if `Vader324Assets` is missing: the hall is built from Parts anyway, so only the hilt and dressing fall back). **Fallback:** a spec that fails strict validation or a setup error plays a minimal safe version (letterbox, the dark hall, a fixed lens on the two doubles performing the stroke on the same clock so the server damage at 19.30 still reads, then restore); if that also fails, `VaderDirector264` is tried (the `V132N` list order), then the director restores and exits. Kill switch: with `Vader324 = false`, the config block is skipped and the client list still starts with 324, so `VaderDirector324.new` must check `UltimateConfig101:GetAttribute("Vader324") == false` and return `nil` immediately, letting the client fall through to v264 (C7 confirms how `UltimateClient101` walks the list).

### 9.8 Performance budget

Composer ≤ 0.30 ms (seven actors), director ≤ 0.6 ms average and ≤ 1.5 ms worst; `new()` ≤ 80 ms (the hall builds about 600 parts: C7 measures, and if needed builds once per session and reuses it parked); ≤ 600 live particles; ≤ 8 dynamic lights alive, ≤ 3 FX lights, brightness ≤ 2; bloom threshold ≥ 1.25; Low graphics / ReducedFlashes halve particles, drop the FX impact light and calm the strobes.

### 9.9 Build order (vertical slices; each ends with a harness run)

1. Backups; G1 (the hall built at O, light look-dev in the dark, Vader's scale, the hilt, the trooper rig, clearance); camera-only pass with mannequins (geography and screen direction reviewed before any animation).
2. Composer copy (rate map, hall space, clock real, extras) with validator self-tests.
3. Bodies B5–B7 (the clash, the walk, the stroke) with effects off; then B3–B4; then B1–B2.
4. VFX, aura and light; audio; config, client, Cutscenes324 and streaming edits; full QA; owner Play checklist.

## 10. Acceptance tests (chapter C8 turns each into a probe or a manual step)

Reused from 323/BB 324 with these values:

- **Contract:** QA-CON-01 Duration = AuthoredDuration 25.0, DamageAt = ImpactAt 19.30, Name "THE HALLWAY"; -02 spec contact τ ↔ real 19.30 via `C.TauToReal`, cuts and holds equal 8.3; -03 `V132N.DarthVader[1] = "VaderDirector324"` and Cutscenes324 lists him; -04 `UltimateService101` unchanged (bytes/FNV); -05 no fidelity writes, no remotes, no Animation/Animator/AnimationTrack, no `Trail` instances, no stray `rbxassetid` outside the allow-list, no mid-line comments, no edits to protected modules (bytes/FNV before = after, including the Battle Beast 324 rows already present in the shared scripts).
- **Lifecycle:** QA-LIF-01 full run clean; -02 teardown leaves nothing, Lighting equals the snapshot; -03 interrupts at 2.0, 4.31 (just after ignition), 13.2 (inside the slow), 14.07 (inside the hold), 19.31 and 23.0 restore fully; -04 two runs identical counts; -05 foreign lease → our restore skips the camera only; -06 missing `Vader324Assets` → stand-ins, completes; -07 kill switch `Vader324 = false` → v264 plays exactly as before.
- **Motion:** QA-ANI-01 **0 frames over 30°/frame outside declared hit snaps** (all seven actors, every scale); -02 declared snaps ≤ 45°, ≤ 3 frames; -03 root ≤ 20°/frame outside declared spins; -05 **plants ≤ 0.05/frame and ≤ 0.10 total** (declared skids excepted); -06 skids ±15 %; -07 feet ≤ 0.1 below / ≤ 0.06 above the floor while planted; -08 hip roll ≤ 20° in crouches and kneels; -09 R6 crouch/kick standard; **-10 K-01 and K-05 within tolerance at scales 0.8/1.0/1.3/1.6/2.0**; -12 no interpenetration > 0.2 outside contacts (blade vs bodies included: the blade may only touch the opponent at K-05 and never his own body or cape); -13 no limb inside the hall parts; -14 arcs physical; -16 no one-frame jitter; -18 reactions at or after cause (troopers react after the gesture: ≥ 2 frames after the palm's peak; the opponent after K-05); -19 slow motion: angular speed per τ-frame obeys -01; nothing moves during holds except the declared tremor after 14.10.
- **Camera:** QA-CAM-01 cuts exactly on the 8.3 frames; -02 aim ≤ 6°/frame (S09 and S11 ≤ 9 at the hits); -03 position ≤ 2.5 studs/frame; -04 clearance 0.6 to the set and 0.5 to actors; -05 witnesses inside NDC at 16:9, 4:3, 21:9, 19.5:9; **-06 screen direction: on lateral shots Vader travels left → right, the charge and the fire right → left, the throw left → right; no lateral lens on the +x half**; -07 roll ±0.5° unless authored; -08 shake/punch/drift 0 with CameraShake off or ReducedMotion (pressure push-ins stay: they are paths); **-10 the clash frame (14.05): the opponent's torso in the upper-right third, Vader's palm and helmet in the left half, the blade visible between them, nothing occluding the palm**; **-11 (new) the ignition frame (4.30–4.50): the blade's screen position in the centre third, its brightness the frame's maximum.**
- **FX:** QA-VFX-01 no mesh effects, no `Trail`, allow-listed texture ids only; -02 flashes only at 14.05 (dark pulse, not bright) and 19.30, transparency ≥ 0.75, never white; -03 30/60/144 Hz and irregular agree within 10 %; -04 ≤ 600 particles, ≤ 8 lights alive (≤ 3 FX), brightness ≤ 2, bloom threshold ≥ 1.25; -05 nothing of ours left after Destroy; -06 zebra ≤ 0.5 % at the hits (no white blow-out); **-07 (new) no gore reading: no red particle lands on or drips from a body; sparks at K-05 are orange-yellow (hue 20°–50°), not red; the blade never visibly exits the far side of a body**; **-08 (new) the aura is present in every shot where Vader is in frame from S02 on (haze emitter alive and in view, blade light alive while on), and absent after 22.95 except residual haze.**
- **Audio:** QA-AUD-01 ids in the bank or existing VO attributes; -02 captions only while a started line plays, exact text; -03 the hush before 19.30 (beds silent in [19.18, 19.30)); -04 one-shots within one frame; -05 the breath rhythm never overlaps a voice line.
- **Timing:** QA-FPS-01 frame patterns agree; -02 dτ/dt equals the rate map (0 in holds); -03 random-order sampling equals the forward pass.
- **Performance:** as 9.8.
- **Visual (QA-VIS):** effects-off pass at normal speed from the shot cameras; stills at the panels dying, the ignition, the mask, each deflection, the pin, the push, the clash frame, the throw, the walk, the stroke and the final image, each beside its reference receipt.

## 11. Rules of authority (what wins)

1. Owner rules (`99 Vault Administration/Rules/`), then this brief's locked items, then 05 Build sheet (once written), then 04 Reconciliation, then the chapters, then the ledgers.
2. Newer owner rules beat older notes (non-mesh VFX 2026-10-17 beats geometry-only advice; the movement pack 322 beats Loco190; SaberTrailPolicy133 beats any saber-trail suggestion).
3. A measured value (G1) beats a nominal value; the build log records both.
4. When a chapter and a ledger disagree, the chapter's choice stands unless reconciliation adopts the ledger proposal with a reason.

## 12. Change control and reporting

Every deviation from a chapter or the build sheet is logged in `06 Build log.md` (date, step, id, before, after, reason). The final owner report uses **FIXED • IMPROVED • TESTED • FOUND • NEXT** and says what was verified statically, in Edit and in Play. It ends with "Press Ctrl+S, then Publish."

## Appendix A — Glossary

τ: body clock. H: hall space. O: the remote-set origin. sV: Vader's double scale. Hit-stop: frames where τ stops. Clash frame: the S08 composition at 14.05. Declared snap/skid/spin: motion exempt from a probe because the data declares it. Aura: the haze, rim, flicker, hum, breath, camera pressure and grade layers of 3.5.
