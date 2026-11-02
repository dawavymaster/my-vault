---
title: "Goku: kit upgrade 324j (VFX and animation)"
tags: [hero, goku, vfx, animation, update-324]
date: 2026-10-24
status: integrated candidate (installed in Studio Edit mode 2026-10-24, not saved); Play test pending
---

# Goku: kit upgrade 324j

> Owner: "same with GOKU improve his VFX and animations. Non mesh 3d remember."

Back to [Goku](../Goku.md). Sister upgrade: [Invincible 324j](../Invincible/Upgrade%20324.md).

## What changes and what does not

| | Changes | Stays exactly as it is |
|---|---|---|
| Animation | New clips for M1 x4, Kamehameha, Dragon Rush, Solar Flare, Spirit Bomb (raise, hold loop, throw), Instant Transmission | Idle, walk / run (approved locomotion), the v263 ultimate |
| VFX | Every kit effect rebuilt from non-mesh layers (ParticleEmitters, Beams, Trails, flipbook smoke) on the client | Generic VFX181 M1 slash arcs and M1 hit layer |
| Server | The Neon parts the handlers spawned (rings, rays, orbs, Ball shells) are replaced by cues; Spirit Bomb uses an invisible carrier part | Damage, ranges, hit times, knockback, cooldowns, travel, aim steering, cover checks, Kamehameha channel |

**Balance.** No number changed, so whatever HeroPower323 applies to Goku still applies unchanged. No cooldown changed.

**Ultimate.** v263 "LIMIT BREAKER" is a 40 s cinematic re-authored for fluidity on 2026-10-16; it is not weak and is not touched here. Open item: its effect module (GokuFX263) predates the 2026-10-17 non-mesh rule; an audit of its Neon / Ball parts is a separate job.

## Reference receipts

| Move | Viewed (mode) | Taken | Not copied |
|---|---|---|---|
| Kamehameha, Spirit Bomb, Instant Transmission | Vault dossier `04 Characters and Pop Culture/Quality Expansion/Characters/Goku.md` (text); recipes `03 VFX/Non-mesh Production/Design Recipes/02` (charge aura that preserves the fighter) and `03` (directed beam with source, travel, contact) (text) | cupped hands that never pass through the sphere; separate charge / travel / contact; IT with clean departure and arrival, no clone trail; Spirit Bomb as gathered energy from many directions | a TV-length charge |
| Overall energy look | `03 VFX/References/vfx-research-20261014/studies/Owner_01_contact_sheet.jpg`, `Owner_03_contact_sheet.jpg` (16 sampled frames each) | brief bright release, layered curved shapes and rings, quick dissipation, smoke residue that thins out | the pure-white blowout frames (owner: no blinding white) |
| Kicks, punches | `02 R6 Animation/Development Encyclopedia/Combat Animation Studies/Production Lab/01` (text), owner kick standard (compliance O-04) | whole-body kick with chamber, counter-lean, 2-frame contact; punch from support through recovery | |

**Limit (honest):** the vault holds no Dragon Ball footage, so no anime frame was inspected for Goku. The poses are from the dossier text, the recipes and general knowledge of the techniques. Stills of the baked clips were reviewed in Blender (below); motion at normal speed has not been seen in Studio yet.

## Animation

Authored offline in Blender (`Blender/Kit324J/kit324j.py`, anim178 R6 rig, keyed pose-to-pose, no spring smoothing), soles pinned by the rigid-leg solve; baked at 30 fps into `SpiderCombat.GokuClips324`; played by `SpiderCombat.HeroMotion324J` (installed after Anim323). Eclipse Animator could not be used offline; the Gojo 315 Blender route was reused (same rig, same format).

Clips start and end on Goku's current idle (BlenderClips177 Idle frame 0), so the game's own 0.03–0.16 s blends meet the same pose.

### M1 x4 (contract: contact lands at CombatTiming324 `T.Windup`)

The clip's authored contact is time-warped onto the live windup (`HeroMotion324J.Windup`: `CombatTiming324.ForPose(hero, pose)`, scaled to the played length; falls back to the catalog contact).

| Pose | Strike | Beats (s, authored) | Snap |
|---|---|---|---|
| GokuMelee1 (.48) | right straight | coil hips right .07 · contact .16 · hold to .21 · follow .31 · idle .48 | 2.7 frames |
| GokuMelee2 (.53) | left hook to the head | load left .09 · contact .19 · hold .24 · follow .36 | 3 frames |
| GokuMelee3 (.59) | right roundhouse (owner kick standard) | weight onto the left foot .06 · knee chambered into the torso .13 · kick .23 (hips 58°, lean back 14°, right arm swings opposite) · hold .29 · re-chamber .38 · foot lands where it left .52 | 3 frames |
| GokuMelee4 (.69) | dragon fist | low sink, fist at the hip .10 · held chamber .20 · rising drive .28 (left arm thrown back) · hold .35 · follow .48 | 2.4 frames |

### Abilities (absolute time; server beats unchanged)

| Move | Server (unchanged) | Animation beats (s) |
|---|---|---|
| **X Kamehameha** (GokuArachnid089, 3.05) | channel: charge .70, beam to ~2.65 (13 ticks), end burst | right foot steps back .02–.13, left forward .08–.18 (side-on stance) · hands cupped at the right hip .16 · two slow breathing compressions .16–.62 (no tremble) · load .62 · **thrust .70** hips and chest snap square, both arms full extension · recoil decays .80 · braced push with one slow strain sway .95–2.72 · arms drop 2.86 · feet back 2.72–2.95 |
| **C Dragon Rush** (GokuTornado089, 1.35) | Travel .10–.29; hits .32 / .63 / .94 (9 / 9 / 15) | crouch, arms back .08 · airborne dash, body 55° forward, legs trailing .12–.25 · lands into a right straight to the gut **.32** · left knee chambers .47 · **knee .63**, hands pull down · torso winds 52° left, clasped fists overhead .78–.86 · **turning double-axe .94** · follow 1.13 · idle 1.35 |
| **V Solar Flare** (GokuPull089, 1.0) | flash .42, cone 7 studs, 8 dmg | hands rise .12 · palms frame the face .30 · tense beat .40 · **flash .42** arms pop outward · lower .76 |
| **G Spirit Bomb** (GokuAerial089 held, then GokuSpiritThrow324) | hold up to 3.2 s, released by key, then flight | arms sweep out .20 and up into a wide V, chin up .45 (GokuBombRaise324) · hold loop 1.2 s: arms press up and settle (2.5°), slow chest breath; while walking the legs and hip height come from the gait (no skating) · throw: pull back .05, **drive forward .12**, hold .22, idle .55 |
| **Q Instant Transmission** (GokuZip089, .75) | blink .20 → .35 (0.15 s relocation) | two fingers to the brow, head dips .10 · held through the vanish · arrives turned in .35 · guard .47 · idle .75 |

### Bake checks (`Blender/Kit324J/out/kit_report.json`, 30 fps)

| Clip | frames | max joint step / frame | steps > 30° | sole drift | lowest sole corner | witness error |
|---|---|---|---|---|---|---|
| M1 / M2 / M3 / M4 | 15 / 17 / 19 / 22 | 50 / 79 / 59 / 75 (settle frame after the hold) | 2 / 3 / 5 / 4 | ≤ 0.01 | ≥ -0.03 | 0.06 / 0.28 / 0.31 / 0.14 |
| Kamehameha | 93 | 74 (thrust frame) | 4 | 0.048 (left foot, during the snap) | -0.066 | |
| Dragon Rush | 41 | 74 | 12 | ≤ 0.029 | -0.027 | 0.06 / 0.39 / 0.38 |
| Solar Flare | 31 | 43 | 1 | 0.001 | 0.007 | |
| Bomb raise / hold / throw | 15 / 36 / 17 | 29 / 0.4 / 35 | 0 / 0 / 1 | ≤ 0.001 | 0.007 | |
| Instant Transmission | 23 | 66 | 6 | 0.001 | 0.006 | |

Steps over 30° sit on strike frames and on the Dragon Rush take-off / landing (a 2–3 frame snap at 30 fps; the game samples between rows, and CityDirectionalAnimation's joint smoothing softens each step). Witness error is the distance from the striking hand / foot to its contact point; R6 arms reach about 1.6 studs from the shoulder, so contact points sit at the opponent's front surface (2.3–2.45 studs ahead).

Stills (side and three-quarter, every beat above): [Goku 324j review sheet](../Media/Kit%20324j/Goku%20324j%20review%20sheet.jpg).

## VFX (non-mesh, client: `SpiderCombat.HeroFX324J`)

Palette: ki = pale-cyan core `C3(200,236,255)`, blue body `(96,196,255)`, deep-blue rim `(26,86,214)` (never pure white). Solar Flare = pale gold `(255,226,150)` / `(255,244,206)`. Hits = warm gold `(255,214,150)`. Dust takes the colour of the ground it comes from (raycast).

Textures are all already uploaded: `VFXTextures165` (orb, flare_x, star4, ring_sharp, ring_soft, rocks, crescent_thin, sunburst) and `VFXTextures181` (spark_streak, shockwave_ring, smoke_flip4x4, smoke_puff, energy_strip, trail_soft, noise_tile, wind_strip, ground_cracks). Nothing new is uploaded.

### X Kamehameha

| Layer (job) | Carrier / space | Key properties | Birth → end |
|---|---|---|---|
| Charge sphere (stored power) | invisible part moved to the palm midpoint every frame; locked | orb sprite 0.5 → 2.0 studs over 0.7 s, inner core 0.25 → 0.85, Rate 40, LightEmission 1 | pose start → release |
| Inward gather (direction of charge) | 5-stud sphere part, Surface, Inward | spark_streak VelocityParallel, Speed 9–12, Life .24–.3, Rate 24 (12 reduced) | pose start → release |
| Ki aura (the fighter powering up) | box part on the torso (2.6 × 4.6 × 1.6), Volume, world space | wisp, Speed 3–6 up, Accel +10, Life .35–.55, Rate 30 (15), transparency ≥ 0.45, face kept clear | pose start → release |
| Ground lift (scale) | ground raycast | dust ring 1.5 → 7 studs; 4 stones floating up slowly (Accel +2) | +0.08 s |
| Charge light | on the charge part | PointLight 0 → 2, range 6 → 12 | → release |
| Release | at the palms | flare 6.5, ring across the beam 1.2 → 7, second soft ring 1.6 → 10 (+0.04 s), smoke shove behind the feet | first Beam090 tick |
| Beam rim (edge on bright maps) | Beam, hands → endpoint | noise_tile, width 0.8w → 1.15w, transparency .55, LightEmission .25, deep blue | sustain |
| Beam body | Beam | trail_soft, width .62w → .95w, transparency .25, flow 3 | sustain |
| Beam core | Beam | energy_strip, width .3w → .42w, transparency 0, flow 6, pale cyan | sustain |
| Ripples (beam ripples, VFX-08) | attachment at the hands, Up = beam direction | ring_sharp VelocityPerpendicular, Speed 80, Life = length / 80, Rate 9 | sustain |
| Travelling sparks | same attachment | spark_streak, Speed 70–110, spread 4°, Rate 28 (14) | sustain |
| Contact head | part at the endpoint | glow orb 6 studs, radial streak burst every 0.12 s, smoke Rate 10, stones Rate 5, PointLight 2.2 / 16 | sustain |
| Dissolve | along the line | 6 spark puffs, widths shrink over 0.2 s | BeamEnd |
| End blast | the channel's last point | orb flash 3 → 15, upward streak column, ground shock ring, smoke 8, stones 8, cracks 1.4 s, light 3 / 26 / 0.35 s | Combat090 ImpactFrame (power 1) |

Width w = the channel width (4.6). Beam endpoint smoothing copies CombatFX090 (1 − e^(−27 dt)). The channel's server events are unchanged; CombatFX090 skips Goku while the kit is on.

### C Dragon Rush

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Take-off ring | at the start, across the dash | ring_soft 1 → 6, pale air | GK.rush |
| Take-off dust | ground | 6 puffs thrown back | GK.rush |
| Ki ribbon | Trail on the torso (1.8 studs), wind_strip | Life .14, pale cyan → blue, on for the dash only, then Clear() | GK.rush, dash length |
| Hits 1–2 | contact point | flare 3.6 warm gold, 10 streaks along the force, ring across it | GK.rushHit (sent only on a confirmed hit) |
| Hit 3 (finish) | contact point | + ki orb burst 6, soft ring 2 → 13, ground shock + 4 stones, light 2.5 / 18, shake; local caster: FOV +5, 2-frame cool grade | GK.rushHit h=true; server pose freeze 0.06 s |

### V Solar Flare

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Palm glows | attachments on both hands, locked | orb 0.4 → 1.1, pale gold | pose +0.18 → 0.42 |
| Flash | 0.9 studs in front of the face | sunburst 2 → 12 (transparency .25), flare 8, 22 radial rays (Speed 60–95, Life .12–.2), ring across the look 1.5 → 11, light 3 / 26 / 0.35 s | GK.flare (the server's 0.42 pulse) |
| Blinded viewer | local screen | pale-gold flash: 0.5 alpha for 0.6 s when within 9 studs in front, 0.2 / 0.35 s within 26 studs; ReducedFlashes shrinks it (F.flash) | GK.flare |

### G Spirit Bomb (on the server's invisible `SpiritBomb324_<id>` part)

| Layer | Carrier / space | Key properties | Phase |
|---|---|---|---|
| Core | attachment, locked | orb sized 1.05 × the bomb, Rate 26, Life .18 | hold + flight |
| Rim | attachment, locked | ring_soft 1.25 × the bomb, transparency .4 → .75 (bright edge) | hold + flight |
| Surface plasma | the carrier part, Sphere Surface, locked | star4, Rate 30 (15) | hold + flight |
| Gathering energy | client part (bomb + 22 studs), Sphere Surface, Inward | spark_streak, Speed 16–22, Life .5–.65, Rate 26 (12) | hold |
| Rising motes | ground disc under Goku (12 studs) | star4 up, Speed 6–12, Life .9–1.3, Rate 14 | hold |
| Hands to bomb | two Beams (hand attachments → bomb bottom) | energy_strip, width .25 → .6, transparency .5 / .35, flowing up | hold |
| Light | on the carrier | 1.4 → 2.6, range 8 → 30 with size | hold + flight |
| Flight trail + shed | Trail across the bomb (0.84 × size) + sparks | Life .3; sparks Rate 30 (world space) | GK.bombGo |
| Impact | impact point | orb flash to 2.4 × splash radius, flare, upward column (18 streaks), 16 sparks, ground shock to 2.2 r, dust ring, smoke 12, stones 12, cracks 1.4 s, second shock ring +0.08 s, light 3 / 30 / 0.4 s, shake; viewers within 3 r get a 2-frame cool grade | GK.bombHit |

The server still sends `H.quake` (SeismicWave088 debris) and the destruction blast; those are physical debris, not effects.

### Q Instant Transmission

| Layer | Carrier | Key properties | Trigger |
|---|---|---|---|
| Finger glint | attachment on the right hand | star4 Rate 24, 0.14 s | pose +0.04 |
| Departure collapse | where he stood | shockwave ring facing the camera 4.8 → 0.3, 10 vertical streaks, small flare | GK.it |
| Vanish | his own parts (LocalTransparencyModifier, F.hide) | hidden for the 0.15 s relocation, 0.15 s fade back | GK.it |
| Arrival reveal | where he lands | ring 0.3 → 5.4, vertical streaks, dust ring on the ground | GK.it + 0.15 s |

No line joins departure and arrival (it is a relocation, not travel) and no avatar copies (owner rule).

### M1

The generic VFX181 M1 slash arcs and M1 hit layer stay for hits 1–3. The dragon fist (hit 4) adds a ki pop (orb 3.4, 8 streaks) on a confirmed hit.

## Sounds (all from the existing Sound135 bank)

charge, hum (loop, 0.9 s) · laserBlast at release · beam (loop) · explosion at the end · whoosh (rush) · punch / body / cracky (rush hits) · shimmer, whiteLight (Solar Flare) · warpBuild, hum (bomb hold), spiritFly (throw), warpBoom + explosion2 (bomb impact) · teleport (IT, both ends). No new audio; no voice.

## Performance budget

| Item | Budget |
|---|---|
| Carriers (whole kit, both heroes) | cap 240 live; refused past it or when FX135 is busy (1,500) |
| Peak particles, one Kamehameha | about 260 (charge ~90, beam sustain ~150, head ~40) |
| Peak particles, one Spirit Bomb at full size | about 220 hold, ~170 impact |
| Lights | ≤ 3 kit-wide at once; Brightness ≤ 3, Range ≤ 30, all fade within 0.4 s (the beam and bomb lights live for their phase) |
| Beams | 3 per Kamehameha, 2 per Spirit Bomb hold |
| Reduced tier (ReducedFlashes or graphics ≤ 3) | every Rate and burst count halved; flashes shrink; grades become a soft vignette. Source, direction, contact and timing are kept |
| Range | nothing is built beyond 230 studs from the camera |
| Lifetime | every layer is gone ≤ 1.6 s after its moment (cracks 1.4 s) |

Not profiled yet (no Play): particle counts are estimates (Rate × Lifetime plus bursts) from the code, not MicroProfiler captures.

## Files

| Where | What |
|---|---|
| `RS.SpiderCombat.HeroMotion324J` | motion + the kill switch (attributes `Enabled`, `Goku`, `Invincible`) |
| `RS.SpiderCombat.GokuClips324` | baked clips |
| `RS.SpiderCombat.HeroFX324J` | client VFX (loaded by FX135Client) |
| `SSS.Kit324J` | server cues (loaded by Rework116 W.Load) |
| One-line hooks | RosterMotion (install after Anim323), FX135Client (load list), Rework116 (W.Load list), CombatFX090 (skip Goku / Invincible while on) |
| Source | `RobloxGames/Blender/Kit324J/` (`kit324j.py`, `kit324j.blend`, `game/*.lua`, `review/`) |

The clips are small (38 KB) and needed in every match, so they live in ReplicatedStorage like GojoClips315; nothing goes to OnDemand310 because no prop or template is used.

**Kill switch:** `HeroMotion324J` attribute `Goku = false` returns the old poses, the old server visuals and the old effects at once (read on every cast). `Enabled = false` does both heroes.

## Studio install 324j (2026-10-24, Edit mode, not saved)

- **Installed** (local http.server + loadstring check + UpdateSourceAsync): `RS.SpiderCombat.HeroMotion324J` (attributes `Enabled`, `Goku`, `Invincible` = true), `GokuClips324`, `InvincibleClips324`, `HeroFX324J`; `SSS.Kit324J`; preview harness `ServerStorage.KitPreview324J`.
- **Hooks** (inserted by anchor, never a whole-source replace): RosterMotion (`HeroMotion324J` installs right after Anim323; the Rick / Harley `Motion324` line stays after it, each only touches its own heroes), FX135Client (`HeroFX324J` in the load list), Rework116 (`Kit324J` in the W.Load list), CombatFX090 (`own324j` guard on Beam090, Combat090 and the family cast cue). All four still compile.
- **Backups:** `ServerStorage.UltimateBackups/{RosterMotion,FX135Client,Rework116,CombatFX090}_pre324j`.
- **Balance check:** HeroPower323 scales all of a hero's damage in Combat.Hit (Goku ×1.102, Invincible ×1.071); every hit still goes through the same handlers and R.Hit, so it applies unchanged.
- **Tests (Edit, stubs, no game requires):**
  - `test_motion324j`: all 20 clips sample finite poses; the M1 contract (Anim323's contact rule: farthest reach, ridden to its peak) lands within 0.024 s of CombatTiming324's windup for all 8 M1s at the authored length and at 80 % length; Spirit Bomb raise → hold seam 1.4°, loop seam 0.04°; kill switch returns the old pose.
  - `test_server324j`: every wrapped action runs its old handler with no Neon call leaking, sends the expected cues (GK.rush/rushHit ×2, GK.flare, GK.it, IV.cross/crossHit, IV.combo ×4, IV.resolve, IV.up/dive/meteor, IV.brake) and still reaches Travel / Area / Hit; the Spirit Bomb rewrite charges, flies, splashes and removes its carrier; the kill switch hands back the original runtime (and the 116 Spirit Bomb).
- **M1 contract fix found in Studio:** the first bake's strikes kept reaching after the contact (up to 0.12 s late). The bake now caps the striking limb after contact (it may not pass the contact's reach; eased back toward a hanging limb) and the hook / dragon fist follow-throughs retract. Cost: one fast settle frame after the hold (Goku M2 79°, M4 75°).
- **Preview stills** (KitPreview324J on a temporary floor 600 studs up; camera restored; nothing left behind). Short bursts were caught with the harness slowed ×12: [Media/Kit 324j](../Media/Kit%20324j). Fixes made from them: the Kamehameha's dark noise rim read as a flat slab → soft rim and a tapered beam; the contact glow hid the target → smaller and bluer; the ki aura washed out on a bright floor → bluer, less additive; Solar Flare read white → saturated gold; big blasts had no readable silhouette → camera-facing glow shells (Kamehameha end, Spirit Bomb impact, Meteor crater).
- **Not verified:** nothing has run in Play (cue arrival, the server carrier's smoothness, Trails on moving characters, 60 fps with several casters). The Console shows the known GameClock150 clone loop errors from earlier sessions (Animations 323 side note); none came from this kit.

## Fix 324o (2026-10-24, after the owner's Play test)

> Owner: "spirit bomb doesnt appear, improve KAMehamaha, make it bigger".

**Spirit Bomb invisible: cause.** The place file held **five stray, empty `ExpansionEffects089` folders** in Workspace, saved by earlier edit-mode tests that required ExpansionRuntime089. In Play the runtime creates its own sixth folder, but `HeroFX324J` looked up the server's carrier with `workspace:FindFirstChild("ExpansionEffects089")`. That returned a stray, empty folder, so the bomb was never drawn. StreamingEnabled is on as well, so a carrier can also reach a client late or not at all.

**Fix.**
- The client now draws the bomb on its own invisible part for its whole life: raise, hold, throw, flight and impact. It never depends on finding the server carrier. The server sends the carrier as an Instance in `GK.bomb`; the client also searches every folder with that name.
- While the carrier is streamed in, the client copies its exact position and size. Otherwise it computes them like the server does: during the hold, above the caster, growing 2 → 13 studs over 2.4 s; in flight, from the release point toward the aim at the speed sent in `GK.bombGo`.
- The five empty stray folders were removed from Workspace; they were empty and the runtime makes its own. Any other client code that looks this folder up by name had the same problem.
- Tested in Edit with no server carrier at all: the bomb draws, grows (10.3 studs at 1.8 s, matching the server formula) and flies.

**Kamehameha 324o (visual only; damage, range, width and hit timing unchanged).**
- **Beam:** a soft round glow volume (orb particles flowing along it, 6 → 10 studs), a blue body (3.2 → 5.6), a white-blue core (1.5 → 2.5) and a streaked vein. The opaque body stays inside the channel's 3.8-stud hit radius, so the hitbox was not widened.
- **Swirl:** two emitters orbit the axis at the hands (3 turns a second, radius 1.9); their particles fly straight, so the trace is a double helix. Larger rings (5 → 7.5) travel down the beam.
- **Charge:** the sphere grows to 3.4 studs with a ring halo, electric crackle flipbook at the sphere and two lightning arcs between the cupped hands, re-shaped every 0.07 s.
- **Muzzle:** an 11-stud flare, a sunburst, three rings opening along the beam (to 9, 13 and 17 studs), wind crescents behind and a dust shove.
- **Along the path:** a scorch mark and a dust puff every 0.18 s where the beam runs within 8 studs of the ground (they clear in 1.2 s).
- **Impact head:** a 5.5-stud glow, radial sparks, smoke and stones.
- **End blast:** an orb to 19 studs, a glow shell to 22 and a second to 28, an upward column, a ground shock ring to 26, 14 stones, 12 smoke, cracks, and a 2-frame cool grade within 30 studs.
- **Screen shake:** at the release (1.0, 70 studs), while firing every 0.25 s near the hands and the head (0.35–0.45, 45–50 studs), and at the end blast (1.8, 90 studs).
- **Budget:** about 280 particles at peak with 3 beams; every Rate is halved on reduced effects.
- **Backups:** `UltimateBackups/HeroFX324J_pre324o`, `Kit324J_pre324o`.

Stills: [Studio 09](../Media/Kit%20324j/Studio%2009%20Goku%20Kamehameha%20324o%20%28bigger%29.jpg), [Studio 10](../Media/Kit%20324j/Studio%2010%20Goku%20Spirit%20Bomb%20324o%20without%20the%20server%20carrier.jpg).

Play check: hold G for 1 s and 3 s, walk, and release at a bot, with a second player watching from 40 and 120 studs. The bomb should be visible to both through the hold, the flight and the impact. Then fire X at a bot across open ground: a thick beam with a swirl, scorch along the ground, shake, and a big blast at the end.

## Play-test checklist

- **X:** cast at a bot on open ground and against a wall. Expect: side-on stance, cupped hands at the hip, the sphere grows between the palms, aura and floating stones; at 0.7 s the body snaps square, rings at the hands, the beam's pale core and blue body flow toward the target, rings travel down it, a glowing head with smoke at the contact; the beam ends with sparks and a blast. The texture flows away from Goku (positive TextureSpeed runs Attachment0 → Attachment1).
- **C:** Dragon Rush a bot. Expect: take-off ring and dust, ki ribbon only during the dash, three distinct hits (gut punch, knee, turning double-axe) with gold sparks, the last with a blue ki burst and a short pose freeze.
- **V:** Solar Flare facing a friend. Expect: palms glow at the face, a pale-gold sunburst with rays; the friend's screen flashes pale gold, not white.
- **G:** hold G for 1 s, walk, release; then hold to full size. Expect: arms up, energy streaming in from all sides, motes rising, beams from both hands; no skating while walking; the throw drives the bomb forward with a trail; a big blue impact with dust and stones that clears in about 1.5 s.
- **Q:** IT toward a bot and to empty ground. Expect: fingers to the brow, a collapse shimmer, Goku invisible for a blink, a reveal ring where he lands; no streak between.
- **M1:** four-hit chain on a bot. Expect: each hand or foot is fully out when the damage number appears; the roundhouse plants on the left foot.
- **Kill switch:** set `Goku = false` mid-match. Expect: the old visuals and poses on the next cast.
