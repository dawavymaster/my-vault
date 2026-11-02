---
title: "The Flash"
tags: [hero, dc]
aliases: [Flash]
---
# The Flash

## Identity
- Franchise: DC
- Internal id: `Flash`
- In-game display name: THE FLASH
- Role/title text: SPEED FORCE RUSHDOWN (from DuelCatalog158)
- Colour: RGB 255, 199, 65
- Duel mode style (DuelCatalog158): Lightning pokes and rapid rushes trade durability for initiative.

## Stats
- Health: 180 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135) Flash keeps his own speed-force movement.
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Lightning Throw | unknown | unknown | 12 |
| C | Super Punch | unknown | unknown | 15 |
| V | Speed Barrage | unknown | unknown | 20 |
| G | Grab & Slam | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Lightning Throw | Fire one lane projectile for 83 total damage. 28-stud reach; jump or guard the approach. | 83 | 6 |
| C | Super Punch | Advance 18 studs through the lane and strike once for 95 total damage. A miss leaves recovery. | 95 | 7 |
| V | Speed Barrage | Strike within 6.5 studs 8 times for 97 total damage. Spacing outside the reach punishes the commitment. | 97 | 8 |
| G | Grab & Slam | Bring the attack down within 8 studs for 173 total damage over 2 impacts. The windup gives time to move. | 173 | 20 |
| Q | Speed Force | Focus for 4.5 seconds: +4% damage and +20% speed. The cast can be punished. | 0 | 12 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-24): 324 "Around the World" fight + revolving-run rebuild** (owner: fights and kicks "really suck", add the revolving camera on the run). Same 32 s / contact 25.20. New fights with real kicks (roundhouse, jumping spinning hook, tornado, axe kick, spinning back kick, knee, body roundhouse), a time-slice orbit on the return run (18.15-19.40, world slowed, hard cut back to real time), side-on fight cameras, target-scale support 0.8-2.0. FlashDirector324 (kill switch attribute Enabled=false -> v254). Edit-only, not Play-tested yet. Details: [324 reference breakdown](Flash%20Ultimate%20324/01%20Reference%20breakdown.md) · [324 build and QA](Flash%20Ultimate%20324/02%20Build%20and%20QA.md).
- Note: the place had been running the pre-compliance v254 data; 324 keeps the non-fight sections from the 2026-10-17 compliance re-author.

**Current (2026-10-16): v254 "AROUND THE WORLD" (new cutscene)**: 32 s, 100 damage at 25.20 s (full-speed final punch). Source: [CONTRACT.md](../../../Blender/Flash254/CONTRACT.md).
- Beats: near miss 0.55; barrage 1 (18 hits 1.0-4.3, uppercut juggle 3.2, spike 4.3); lightning circle + push-off 6.4; the run in the in-game sprint (baked in the data) city -> desert 7.6 -> jungle 8.7 -> snow 9.57 -> ocean 10.43; Earth 11.73, two laps from 12.4; the zoom 16.4: top-down dive onto the trail head, through the cloud deck (sky set, 17.23) and out onto Flash running in the city (17.9), matched screen position/direction at both cuts; plant 19.9; barrage 2 (52 hits 20.2-25.2: machine-gun punches, palm, elbow, back kick, knee, flank flurries, hook, uppercut); final punch 25.2 (no slow motion, 2-frame hit-stop); foe lands 25.65; flick 29.0; cover 31.6.
- Modules: FlashChoreography254 / FlashStage254 (adds the sky dive set; jungle + snow sets now real) / FlashFX254 (barrage stars, streaks, fist blurs, dash lightning, sized speed head, heavy-hit shock rings + light) / FlashDirector254 + Flash254Data. Assets: Flash250Assets.Sky + FX254. Config Heroes.Flash 32 s; client -> FlashDirector254. Backups ServerStorage UltimateConfig101_pre254, UltimateClient101_pre254. QAUlt188 OK.

**Previous (replaced 2026-10-16): v250**
- Name: AROUND THE WORLD (v250, owner 2026-10-14, built from the [DC cinematic prompt package](../../91%20Shared%20References/Reference%20Collections/DC%20cinematic%20prompt%20package.md) Flash brief)
- Duration: 30 s. Impact and the single damage event at 23.2 s (was 37 s / damage 36.75).
- Config: UltimateConfig101 (backup ServerStorage.UltimateConfig101_pre250); client loads FlashDirector250 (backup UltimateClient101_pre250).

**Shots:** 0-2 the punch that never arrives (near miss 0.65) / 2-4 palm redirect, body shot 3.067 / 4-7 Mawarikomi orbit (authored 277 deg, not 210: start/end points force it) / 7-10 city push-off 7.35, desert, ocean / 10.9 cut to Earth / 12-18 three laps, 2 s each, start crossing on the Brazil coast / 18-21 back through ocean to the same city instant / plant 22.40, rising body strike CONTACT 23.20 / launch, land x 9.3, slide to 12.6, Flash brakes 25.3 / 27-30 glove look, flick 28.52, final pose.
**Subtitles:** "You're going to miss." 0.95-2.25, "Back already." 21.05-22.35, "You should see the commute." 27.4-29.2 (plain white, letterbox).

**Modules:** FlashDirector250, FlashChoreography250 (samples Flash250Data at 30 fps), FlashStage250 (city/desert/ocean/earth remote sets from Flash250Assets, fallbacks), FlashFX250 (real-model echoes, gold lightning, Earth route head + decaying ribbon + lap pulses, push-off, ocean wakes, impact ring/chips/dust, suspended drops/paper that fall at 24.5+). Flash250Data is split into Caster/Target/Camera children (200k source limit). v112 modules kept for rollback.
**Sources:** Blender/Flash250 (CONTRACT.md, anim/flash250_anim.py, env/*.py, out/*.fbx + manifests, game/*.lua).

## Skins
- Wally West Flash: cosmetic variant. Source: Skin089.
- Mobius Chair Flash: cosmetic variant. Source: Skin089.

## Status
- Ultimate: Very short bolts may look slightly thick. The G1 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. Test with and without the asset folder, on Low quality with Reduced Flashes, and with Destroy called mid-sequence. Textures are procedural images made in Python.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134A, Catalog134B, Catalog135D, Catalog135F, Catalog135M, Catalog135N, Catalog157, CopyCatalog133, Cues135D, Cues135F, Cues135M, Cues135N, Duel170H09, Duel170H13, Duel170H_Flash, Duel170H_Ichigo, HeroCatalog084, Motion134A, Motion135D, Motion135F, Motion135M, Motion135N
- Server scripts: Flash

## Speed clones (2026-10-10)
- Idle twitch and running copies are see-through clones of the real model (Cues135F `realGhost189`), purely visual: anchored, no collide/query/touch, collision group `Ghost189`.
- `Ghost189` is registered by `ServerScriptService.GhostGroup189` on every server start. If clones ever push players again, check that script exists.

## v254 non-mesh VFX rework (2026-10-17, on disk, not installed yet)
- Owner rule: non-mesh VFX for everything except Green Lantern. `FlashFX254` is rewritten with Beams, Trails and ParticleEmitters only. The meshes left are the debris chips and the sets.
- Reference receipt: Flash_Injustice.mp4 (1.0-2.0, 4.2-5.8, 7.4-9.5, 12.8-13.8 s) and the Chukroid lightning clip HFsw4pYYQPo (7.4-9.2, 23.4-25.4, 49.2-51.6 s). These were sampled frames, not continuous playback.
- Open: Studio install, a play-mode visual check at the listed times, and an owner decision on the see-through afterimages.

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## 237 G rework: orbit onslaught (2026-10-13, owner)
- G now: dash in, pin the enemy, race ~3.2 laps round them in 1.25 s (speed-clone afterimages, lightning ring, 8 alternating punches x2), stop in front for a huge uppercut (10) that launches them ~13 studs, spring after them into a front-flip kick (16) that drives them into the ground (slamImpact117 crater + knockdown), then land. Total ~44 dmg (old grab+slam 42). Old grab/carry/dive version kept in ServerStorage.Flash_pre237 (dashCombo still used by C).
- Code: ServerScriptService.Flash orbitCombo (server-owned motion via beginMotion/stepMotion, victim pinned by CFrame, roof-safe launch height).
- Clips (`Blender/Flash237/flash237_anim.py` -> ReplicatedStorage.SpiderCombat.Flash236Clips via SpiderG215Motion): Flash236JabR/JabL (.14), Flash236Uppercut (.45, contact .17), Flash236FlipKick (.62, kick .44); refs Injustice Flash speed punches, uppercut launcher, Injustice 2 flip kick. Not yet playtested.
- 2026-10-13 (238, owner: flip kick not visible): Flash236FlipKick lengthened to 0.8 s: rise + tuck 0-0.3, slow full front flip over the top 0.3-0.62 with dense afterimages and a lightning trail, axe kick at ~0.66. Server timing matches.
- 2026-10-13 (239-240): the server now spins Flash's whole body through the front flip (root CFrame, always visible; the clip only tucks and kicks). Blender lightning `Blender/Flash237/fl239.py` (Bolt1-3 jagged segments with a fork, twin-strand Ring) for the orbit trail + a spinning ring round the enemy, tinted by the speed palette; code ready in Flash (fl239/bolt239), falls back to old bolts until `out/FL239_All.fbx` is imported into ServerStorage.FL239Assets (attribute Offset239). All Flash236 clips re-run through the liveliness pass.

- 2026-10-13: Flash G 246 (owner: dislikes single front flip kick): after the uppercut Flash does 3 rapid front-flip kicks (.3 s each, server spins the root 360 deg, clip Flash246FlipKick), a lightning bolt trail follows his right foot every frame (bolt239), each kick lands with a Blender KickBurst (Blender/Flash237/fl246.py -> ServerStorage.FL239Assets.KickBurst), a 50 ms hit-stop, and knocks the victim lower; third kick drives them into the ground slam. Damage 4+4+5+3 (was 16 slam). Backup ServerStorage.Flash_pre246.


## Research session 4 — 2026-10-15

[Flash orbital scale and Lantern construct staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Flash%20orbital%20scale%20and%20Lantern%20construct%20staging.md) adds 32 inspected stills and original production guidance. Existing user-provided Injustice clip; scale transition sampled, complete lap count unverified. Research only; no live animation or gameplay changes.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/The%20Flash.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: barrages restructured into readable groups (3-4 fast jabs closed by a held accent hit; one dash move per ~0.6 s), spinning heel kick 450->270 pivoting on a planted foot, final punch gets a 6-frame wind-up (contact 25.20, full speed, unchanged), dashes 3 frames with the facing turn inside the dash, camera one shot per group. Fight joint steps >30 deg 73/24 -> 4/4, planted-foot slide 18 -> 12 frames. FX: heavy ring now on accent hits (detected by the pause after them), fist blur covers the whole second barrage. Known: the high-speed run still skates (stride cannot match 34-290 studs/s without changing the approved sprint). Old data ServerStorage.Flash254Data_prefluid.
- 2026-10-17 automated compliance audit (read-only, data level): [Flash254 report](../../14%20Studio%20Production/Workflows/Compliance/reports/Flash254.md) lists every [AUTO] rule with worst values and failure times for the fix pass.

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/02%20Flash%20-%20speed%20needs%20a%20geography%20reset.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

## 332 G rework: Shoulder Charge ×2 + clone removal (2026-10-26, owner)
- Owner: "make the Flash's G move a charging dash that shoulders his enemy and knocks them away, make him have 2 of it ... slightly less dmg but put together if he hits both it does the regular damage." Then: "really really good VFX, non mesh"; "more anticipation, he bends down into a sprinter pose smoothly and then dashes"; "remove that cloning effect ... make VFX for his trail, really nice and dense"; "remove the clone thingy, the vibration thingy".
- G (`Aerial`) = `shoulder332` in ServerScriptService.Flash: 2 charges (attributes FlashGCharges332 / FlashGRecharge332, one refills every 26 s), 0.55 s lockout between charges, 22 damage each (old orbit G = 44 total; the game's global scaling shows 23.9 each), knockdown + launch (64 forward, 26 up). The 2nd charge may target the 1st charge's victim during its knockdown. Without a target he charges 30 studs toward the aim.
- Motion: 0.36 s `FlashSprintSet332` (sink → deep sprinter split → coil → push), then `FlashShoulder332` (side-on left shoulder, contact at u=.6, braced recovery). Both clips are in StrikeMotion116 (A table); every key is ground-solved so the lowest foot meets the floor.
- VFX (non-mesh only): charge-up crackle beams and inward sparks while set; push-off ground ring + sparks + lightning flipbook; during the dash, aura sparks, embers, pressure rings off the shoulder, foot dust, 3 ribbon trails and re-forking body lightning; impact flash, double shock ring, forward spark spray, lightning burst and radial beam forks, smoke, ground shock and dust, a brief PointLight, and a lightning ribbon on the launched victim.
- Clones removed: server `echo()` is a no-op (body kept for rollback), and Cues135F no longer makes Flash run ghosts or idle vibration copies (Reverse-Flash and A-Train keep theirs). New trail (F.Equip): core and glow ribbons on the torso, arms and legs, plus spark, lightning-flipbook and ember emitters and foot sparks; on while sprinting (>18 studs/s), boosted or attacking.
- Labels: CopyCatalog133, UniverseMenu, the IsagiClient key table and the in-match HUD card (SpiderClient `lanternNames`) say "Shoulder Charge"; the card shows "READY x2" or "READY x1" with the charges left (FlashGCharges332) once G has been used.
- Verified in Play: damage 23.9+23.9, the third press is refused until a refill, the stage/pose sequence is correct, a mid-dash VFX still, and no idle clones in 2 s. Pose sheet checked in Edit. **Not verified**: normal-speed motion watched in a live match, the run trail at full sprint, and how the HUD shows charges (no charge pip).
