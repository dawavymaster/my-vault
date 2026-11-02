---
title: "Satoru Gojo"
tags: [hero, anime]
aliases: [Gojo]
---
# Satoru Gojo

## Identity
- Franchise: Jujutsu Kaisen
- Internal id: `Gojo`
- In-game display name: SATORU GOJO
- Role/title text: LIMITLESS CONTROLLER (from DuelCatalog158)
- Colour: RGB 149, 154, 255
- Duel mode style (DuelCatalog158): Red displaces, Blue draws in, and Infinity answers a committed attack.

## Stats
- Health: 200 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Reversal Red | unknown | unknown | 14 |
| C | Lapse Blue | unknown | unknown | 16 |
| V | Infinity Counter | unknown | unknown | 26 |
| G | Hollow Purple | unknown | unknown | 34 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Reversal Red | Fire one lane projectile for 95 total damage. 29-stud reach; jump or guard the approach. | 95 | 8 |
| C | Lapse Blue | Catch within 22 studs, draw the opponent closer, then strike for 78 total damage. Guard prevents a free approach. | 78 | 10 |
| V | Infinity Counter | Read an incoming hit during a 0.55-second window and answer for 88 damage. Waiting it out punishes the recovery. Answers close and ranged attacks. | 88 | 11 |
| G | Hollow Purple | Commit to a 34-stud sustained lane beam: 5 ticks, 182 total damage. Recovery leaves an opening. | 182 | 22 |
| Q | Limitless Step | Warp up to 12 studs along the lane. Reposition without damage immunity. | 0 | 6 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: UNLIMITED VOID (2026-10-20, Gojo 315; was THE STRONGEST)
- Duration: 24 s (was 54.6 s)
- Damage: 100 at 18.20 s = Hollow Purple contact; ImpactAt = DamageAt = 18.20, so the hit, the 30 splash (r 12) and the city blast happen in one tick (one damage event)
- Config: UltimateConfig101 (`Heroes.Gojo`); director GojoDirector315 (see [Gojo 315 T ultimate](#gojo-315-t-ultimate-domain-expansion-unlimited-void))

**Old beats (THE STRONGEST v124/132, kept as the fallback director):**
- 1.12 the enemy punches; 1.9 Infinity stops it; 4.45 rejection blast.
- 12.35 Blue; 15.15 reappears; 16.45-20.2 close combo, then launch.
- 21.55 second Blue; 25.95 Red; 28.3 crash.
- 32.8 the two orbs touch; 35.35-36.9 "Hollow... Purple", fired at 36.9.
- 40.7 Domain Expansion; 41.3 Unlimited Void; 45.98 impact.
- 52.45 walks away; 54.1 damage.

**Effects:** Hollow Purple as counter-rotating red and blue spiral shells round a violet body, six-band helical funnel trail, 24-blade Blue vortex, spiked Red sphere, crest shock rings, hex-lattice Infinity shells, gyroscope rings for the Void.

**Modules/director:** GojoDirector132, GojoChoreography124, GojoFX124, GojoStage132 (GojoDirector124 is older).

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: None listed specifically. The G3 install notes say none of the October 2026 rework has been run in Roblox Studio yet. It is additive: if the hero's 189Assets folder is missing, the old effects are built instead.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Duel170H_Gojo
- Server scripts: Gojo, GojoRework089

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Satoru%20Gojo.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

<!-- gojo-315-kit -->
## Update 315 (2026-10-20): kit makeover, Part A (idle, M1 x4, X Red, C Blue, V Infinity, G Hollow Purple, Q Blue step)

Brief: [Gojo makeover - director prompt](../../01%20Cutscenes/Production%20Guides/Gojo%20makeover%20-%20director%20prompt.md), sections 1-4 and 6-9 (the T ultimate, section 5, is a separate agent's work). Damage, cooldowns, hit shapes and server timing are unchanged. The server still owns every hit; the visuals moved to client cues.

### Reference receipts
| Move | Reference viewed (review mode) | Taken |
|---|---|---|
| Idle / loco | JJS "Full Gojo Guide" (90 Research Archive/Campaigns/Intensive Research 2026-10-15/Media/Tutorials/ahNrtdXLens.mp4, 7 s, single frame); brief text for S1/S2 walk shots (the anime walk was **not** viewed: no local clip) | the relaxed R6 stand, arms close to the body; pocket hands, weight on one leg, lean back and head tilt come from the brief |
| M1 x4 | JJS guide 22-24 s (sampled frames, genre read at gameplay distance); brief text (S1 Jogo, S2 Toji close range not viewed) | one hand only per strike, the other stays pocketed; small fast contacts; a blue ripple at each contact, crimson micro-pop on the 4th |
| X Red | JJS guide 26-30 s (sampled frames: red point, red burst at the target); JJK S2 "Gojo's Hollow Purple" clip (7LzDcr20SHc.mp4) 82 s radial burst frame. The anime Red shot itself is **not** in the local library | a pinpoint at the raised two fingers, shedding outward; a short cone and two rings at release; a straight path; a crimson blast with hard-edged dust |
| C Blue | 7LzDcr20SHc.mp4 70-78 s at 1 fps (contact sheet + frames 75 and 76.5 s): angular stone chunks lift and hover around Gojo, pulled in | a small intense cyan point; streaks moving inward; debris chunks ripped from the ground spiralling in; then the collapse |
| V Infinity | brief text (S1 ep. 7 fist stop, S2 Toji blade stop); not viewed (no local clip) | no wall or shell: the stop is the effect; a faint refraction ripple at the stop point, colour drained from the attacker, silence then a hum |
| G Hollow Purple | 7LzDcr20SHc.mp4 100-120 s at 1 fps (frames 103, 104.5, 106, 108.5, 114, 115 s): tiny red and blue points drift together in the sky and wind into concentric blue and red rings; a violet point with a star flare and a thin ring at the two-finger tip; a white frame (not copied: owner's no-white rule); a straight erased channel through buildings in violet | red in the right hand, blue in the left, the spirals collide between the palms, a violet point is born with a star flare and a thin rim; it flies as a mass wrapped in counter-rotating red and blue helices and leaves a straight carved trench; contact = held silence, then the burst and late dust |
| Q Blue step | JJS guide (teleport reads), brief text (S2 Shibuya teleporting; not viewed) | an inward pop where he was, two light echoes on the path, an outward ring where he lands |

Limits: sampled frames only, no audio review. Hollow Purple is the only technique seen in the actual anime footage here.

### What changed
- `ReplicatedStorage.SpiderCombat.GojoFX315` (new, client): every kit visual. Non-mesh Beams, Trails and ParticleEmitters on invisible carriers, plus decal strips for the trench. Meshes are used only where the brief allows them: Blue's debris (the reused Aang188 rocks) and Purple's two helix shells (the reused C189 PurpleBlue/PurpleRed). Both live in `ServerStorage.OnDemand310.Gojo315Assets`, streamed through `AssetStreaming310` (`Gojo={"Gojo315Assets"}`). Without that folder, both fall back to particles. One budget cap covers the kit, and particles are halved with ReducedFlashes or Low graphics. Impact frames are a 2-3 frame cold grade with brightness going down (a soft vignette with ReducedFlashes, nothing with HitFlash off). There is one FOV punch at a time. Contact accents fire only on confirmed hits, and marks clear in about 1.6 s. It is installed by `Cues135D.Init`: `require(GojoFX315).Install(F,Q,{Hit=M.Hit,Victim=M.Victim,Watch=M.Watch})`.
- **Cues** (sent by the server as FX135 `{n=...}`): `GJ.red` (charge), `GJ.redFire` (cone, rings, point in flight, dust wake), `GJ.redHit` (blast), `GJ.blue` / `GJ.blueEnd` (pull / collapse), `GJ.inf` (armed ripple), `GJ.stop` (Infinity stop), `GJ.purple` (birth), `GJ.purpleFly` (mass on the server's invisible proxy, trench, late dust). Other hooks: `Hit.Gojo` (M1 ripple, 4th-hit crimson pop, Red/Blue/Counter/Purple contact accents), `Victim.Gojo` (an Infinity shimmer at his feet when hit), the `Watch.CombatPoseAt` fingertip trails and `DashFX191 EX.gojo` (the Q Blue step).
- `SSS.GojoRework089` and `SSS.Gojo`: the Neon/ForceField parts (Red orb, Blue orb and motes, Infinity shell, Purple convergence spheres, wake cylinders, collapse flash, server pulses and R.Impact) are replaced by the cues. Hits, forces, knockback, destruction, live-aim steering, cooldowns and damage are unchanged. Purple's orb is now an invisible proxy part named `HollowPurple315_<id>`.
- `SSS.SpiderCombat`: Gojo's M1 pose is now a 4-step chain (`Punch1..Punch4`, pose names only; the hit timing, damage and the 3-step `combo` counter are unchanged). `SSS.ArenaBotParry` accepts `Punch4`.
- `VFX181.OWN.Gojo=true`: the generic cast and hit layer skips Gojo. `CombatFX090` skips the generic `Hit` burst for Gojo's projectile.
- **Animation:** `RS.SpiderCombat.GojoMotion315` (installed last on `RosterMotion`) plus `GojoClips315`, baked by `Blender/Gojo315/kit/gojo_kit.py` on the anim178 R6 rig (`build_rig('R6')`, authoring copy `gojo_kit315.blend`). The rows are 30 fps, in the same format as BlenderClips177. Clips: `Gojo315_Idle` (4 s loop), `Gojo315_M1` backhand slap, `_M2` palm push, `_M3` rising knee (planted on the left foot), `_M4` two-finger flick, `_Red`, `_RedRelease`, `_Blue`, `_Infinity`, `_Counter`, `_Purple`, `_PurpleRelease`. The server poses were switched to these names (GojoMotion089 and PowerMotion088 are untouched and still work as the fallback with `GojoMotion315.Enabled=false`). Locomotion keeps the approved gait (LocomotionMotion178); only the arms go into the pockets and the head tilts.
- Backups: `ServerStorage.UltimateBackups/{RosterMotion,Cues135D,Gojo,GojoRework089,VFX181,DashFX191,AssetStreaming310,CombatFX090}_pre315`. SpiderCombat and ArenaBotParry already had `_pre315` backups, which were kept.
- Textures (PIL, no text): band `128096101161554`, trench strip `78190030381486`.

### Measured (baked clips, 30 fps)
| Clip | s | frames | max joint step / frame | max sole drift | lowest sole corner above floor |
|---|---|---|---|---|---|
| Idle | 4.0 | 120 | 0.3 | 0.001 | 0.007 |
| M1 / M2 / M3 / M4 | 0.42 | 14 | 41.1 / 33.1 / 30.8 / 37.2 (all on the 2-3 strike frames) | 0.002 | 0.004-0.007 |
| Red / RedRelease | 0.70 / 0.50 | 22 / 16 | 27.5 / 23.4 | 0.001 | 0.006 |
| Blue | 0.80 | 25 | 33.5 (hand thrust) | 0.001 | 0.006 |
| Infinity / Counter | 0.55 / 0.65 | 17 / 21 | 0.8 / 35.6 (flick contact) | 0.001 | 0.006 |
| Purple / PurpleRelease | 1.50 / 0.45 | 46 / 15 | 22.3 / 29.0 | 0.001 | 0.004 |

The joint steps over 30 degrees happen only on strike frames. The server lands M1 hits from 0.075 s, so a strike has only 2-3 frames; ANIM-01's contact-frame exception covers this. The M1 anticipation is 1-2 frames, shorter than TIMING-06's 4. This is a deliberate trade, because the server's 0.075 s hit window is unchanged. The feet are planted with a rigid-leg solve and never slide. The knee's support foot stays pinned.

### Edit-mode stills ([Media/Gojo 315](Media/Gojo%20315), side-by-sides in `Compare/`)
These are stills from `ServerStorage.GojoKitPreview315`, an edit-mode harness. It runs a real-time loop inside one call, emits at each emitter's Rate itself (Edit mode only runs `:Emit`), freezes the particles for the capture, and tears everything down. 01 idle · 02 M1 contact (4th hit) · 03 Red release · 04 Red blast · 05 Blue pull · 06 Infinity stop · 07 Purple birth · 08 Purple flight and trench · 09 Q Blue step. **Caveat:** stills 03 and 05-09 were taken while the ultimate agent's own preview was live. Its cold grade, letterbox, FOV and "HOLLOW PURPLE" title card are not part of the kit. The ReducedFlashes path (no grade, a soft vignette) and HitFlash off (neither) were checked in the harness. Cleanup was checked: nothing was left in the camera, ReplicatedStorage or Lighting.

### Not done / open (needs the lead's Play check)
- None of this has been run in Play. Still to check live: the cue arrival and the Purple proxy replication (the client smooths an anchored part moved on the server), the Blue debris spiral, the M1 4-step chain on players and bots, the Hit/Victim accents, the Q step, and 60 fps with several Gojos.
- The Infinity "attacker double with a micro-tremble" is a colour-drain Highlight plus ripples. There is no body double and no tremble, because the attacker's body is server-owned.
- The Q echoes are light columns, not avatar ghosts (owner rule: no avatar copies on dashes).
- No sound was reviewed by ear. Existing Sound135 names were used.
- The ultimate agent's preview module took the name `ServerStorage.GojoPreview315`. The kit harness is `GojoKitPreview315`.
<!-- /gojo-315-kit -->

<!-- gojo-315-ult -->
## Gojo 315 T ultimate: "Domain Expansion: Unlimited Void"

Brief: [Gojo makeover - director prompt](../../01%20Cutscenes/Production%20Guides/Gojo%20makeover%20-%20director%20prompt.md), sections 1-3 and 5-9 (2026-10-20). Built on the Sukuna 314 template. Edit-mode verified only; **Play is untested**.

**Name decision:** the HUD now reads **UNLIMITED VOID**, not THE STRONGEST. The domain frames the whole scene, from its opening to the shatter, and the name pairs with Sukuna's MALEVOLENT SHRINE. "The strongest" stays as his line in S7.

### Shots as built (24 s, 30 fps, 720 frames; one damage event at the contact, 18.20 s)
| # | Time (s) | As built |
|---|---|---|
| S1 | 0.00-1.60 | A side profile. The target's left jab stops 0.44 studs from his face (the fist trembles; the victim is the only body allowed to tremble). Gojo stands hands in pockets and tilts his head at 0.95. Infinity ripple rings appear at the stop point. Silence, then a low hum. |
| S2 | 1.60-3.00 | An eye-level ECU past the stopped fist. Two cinematic fingers (left hand) hook the blindfold up at 2.05-2.35. The Six Eyes glow, with a thin glint. The frame closes to a manga eye-strip panel with focus lines, and the grade turns cold. |
| S3 | 3.00-4.20 | The right hand comes up (6-frame anticipation) and two fingers flick at 3.25. A crimson pinpoint, a cone and 2 rings follow, with an impact frame. The camera whips with the target as it skids down a straight dust line to z -11. |
| S4 | 4.20-5.60 | Three manga panels: the hand forming the Taishakuten mudra (a part-built hand: the middle finger crosses the index), the Six Eyes, and the target looking up. Then the DOMAIN EXPANSION card at 5.00. |
| S5 | 5.60-8.60 | Impact frame at 5.60. Dark glass panes fold in from far out while the floor floods black-blue from his feet. A dolly zoom inward (FOV 24 to 37, the figures hold their size). Deep space: star dust, rushing light streams, nebula and galaxy-arm beams. The UNLIMITED VOID card and 無量空処 at 6.30. |
| S6 | 8.60-11.40 | The target freezes at 8.70 (no breathing). Streaks of information and text-less glyph flickers pour into its head. Then a wide profile with only the light moving. |
| S7 | 11.40-13.60 | Four planted steps, hands in pockets (z 0 to -5.05), on a low side track. Subtitle at 12.35: "Don't worry. I'm the strongest." |
| S8 | 13.60-17.60 | Arms spread: Blue in the left hand (14.00), Red in the right (14.30). Incantation subtitles at 14.45 / 14.95 / 15.45 / 15.95, over an ECU of the eyes lit blue on one side and red on the other. The hands sweep together at 16.15-16.50. The violet birth at 16.50 fills the frame edge (a dark core, a violet glow and a pale ForceField rim, with counter-rotating blue and red helices). This is the longest hold, 16.50-17.45, with the HOLLOW PURPLE card. Two-finger point at 17.45. |
| S9 | 17.60-18.35 | An impact frame at 17.60. The camera rides behind Purple along the lens axis, with speed lines. |
| S10 | 18.35-21.20 | Contact at 18.20 (a 2-frame hit-stop, then a launch). Total silence: beds out, no contact sound. A straight trench is carved to the far wall at 18.95. The wall cracks like glass from 19.00. The late boom comes at 19.60, with dust walls along the trench. The panes blow out at 19.85 and the plaza returns. |
| S11 | 21.20-24.00 | The plaza (the arena stand-in). The blindfold comes down at 21.55-21.88 and the hands go back in the pockets. A stepping turn, then a stroll off and a small wave at 23.05-23.30. Fade at 23.10-23.50, cover at 23.50. |

### Reference receipts (review mode: sampled frames and contact sheets, no audio)
| Shot | Reference | Taken | Not copied |
|---|---|---|---|
| S2, S4 | JJS montage Z_218hN1xGc domain-transition sheet, 51.2 and 51.7 s (90 Research Archive/Campaigns/Intensive Research 2026-10-15/Evidence) | a close eye panel; split diagonal panels with the DOMAIN / EXPANSION lettering | the creator's coloured captions |
| S5, S6 | the same sheet, 52.8-54.9 s; the overview sheet at 19.9 / 83.5 / 99.4 s | the blue star-field domain around a small figure; radial streams of light; the ink-splash opening, read as an impact frame | the near-white 56.0 s frame (owner's no-white rule) |
| S10 | the same sheet, 53.9 s | the domain breaks into angular shards in an X | the white break-out |
| S8, S10 | Owner_02/03 contact sheets (03 VFX/References/vfx-research-20261014) | a dense head, a brief bright release, quick dissipation, layered colour and black | red as the main colour (Purple is violet) |
| Kit Purple (shared) | the kit receipts above (7LzDcr20SHc.mp4, 100-120 s) | red and blue converging into violet, a straight erased channel | - |
| Canon text | web search, 2026-10-20: the four-line chant "Nine Ropes. Polarized Light. Crow and Declaration. Between Front and Back." is confirmed by a JJK wiki excerpt and fan subtitles; "Don't worry, I'm the strongest" is credited to S1 ep. 2 by two quote lists (exact subtitle wording unconfirmed) | the four-line chant; the line | the 200% "Phase. Twilight. Eyes of Wisdom." lines: one source ties them to Red, so they are not used |

No anime footage of Unlimited Void, the blindfold lift or the Infinity stop exists in the local library. Those shots follow the brief's text and the JJS Roblox interpretation, and are labelled as such.

### Build
- New: `RS.SpiderCombat.GojoData315` (+9 row modules), `GojoChoreography315`, `GojoStage315`, `GojoFX315U`, `GojoDirector315`; `ServerStorage.GojoUltPreview315` (the Edit-mode harness).
- Edited (backups `ServerStorage.UltimateBackups/*_pre315`): `UltimateConfig101` (`Heroes.Gojo`: 24 / ImpactAt 18.2 / DamageAt 18.2 / AuthoredDuration 24; was 54.6 / 45.98 / 54.1), `StarterPlayerScripts.UltimateClient101` (`Gojo=need("GojoDirector315")or need("GojoDirector132")`), `CinemaCues264` (`Q.Gojo315`: Sound135 ids only; hush = contact). GojoDirector132/124 and their modules are untouched, as the fallback. Gojo is not in `UltimateService101.SPECTATED310`, so the HOLD310 trip applies.
- Source of truth: `Blender/Gojo315/ult/anim/gj_anim.py` (anim178 R6 rig maths, lively springs and the bm_core bake, copied from Sukuna314) produces `ult/out/GojoCine315.lua`. `ult/game/split_data.py` splits it into the data modules. `ult/game/*.lua` are mirrors of the Studio modules. Texture: the glyph flipbook `rbxassetid://91896099121872` (PIL, abstract marks only, no letters, numbers or text). Other UI sheets are the 314 uploads.
- **No mesh needs importing.** The Void panes are part-built triangles (2 WedgeParts each, 160 tris; 40 on Low). The Purple, Blue and Red spheres are Ball parts (a Neon core, a ForceField rim). No `Gojo315Assets` are needed by the ultimate; that folder belongs to the kit.

### Measured (bake checks) and Edit-mode verification
- Joint steps over 30 degrees per frame: none for the target, 1 for Gojo (frame 718, a leg lift under the 23.5 s cover). The worst planted-foot drift is 0.071 studs/frame (Gojo, the walk-off steps at 22.6 and 23.4). The target has no slides. Camera aim steps over 4 degrees per frame happen only at the S3 whip (3.27-3.33) and at 17.77. The lens never comes within 0.3 studs of an actor.
- Stills: [Media/Gojo 315/ult](Media/Gojo%20315/ult) (16 stills, `00 contact sheet.jpg`, `Compare/` side-by-sides for S2, S4, S5, S6, S8, S10 and S11).
- ReducedFlashes probe: no impact frame, a vignette pulse instead (0.85), the contact flash at radius 1.4 instead of 2.6. HitFlash off gives the same result. Lights: at most 3 at once, brightness at most 2.0. Bloom Threshold is 1.25, Intensity at most 0.42. No white frame anywhere; impact frames are navy with white linework.
- Cleanup: after teardown there were 0 objects in Workspace, the Camera or Lighting, and the Lighting values were restored. The harness keeps the PostEffect Enabled states. Note: the map's PostEffects (DepthOfField, SunRays, Bloom, Crossroads*, UniverseGrade083) were already Enabled=false in Edit when I checked.
- Static checks: no CollisionFidelity, RenderFidelity or other plugin-only writes; no mid-line `--` comments; all five modules and UltimateClient101 compile.

### Not done / open (needs the lead's Play check)
- None of this has been run in Play. Still to check live: the camera, HUD (Cinematic101Active) and mouse restore; the HOLD310 trip; the damage at 18.20 on a bot and on a player; the audio hush at contact; StreamingEnabled with a remote set at (-61000, 2200, -47000); and 60 fps (unprofiled).
- There is no skip system (the same as Sukuna 314: none exists in UltimateClient101).
- The subtitles are captions with no voice recording (there is no HeroVO_Gojo_*). The brief asks for them, but they conflict with TIMING-08 ("only words actually played").
- S11 ends while he is walking off. This is the brief's choice, not ANIM-22's 1 s held final pose.
- The eye-glow placement is an estimate on the Baki head mesh (about 0.05 studs). The Infinity tremble is about 1.3 degrees at 11 Hz, on the victim only.
<!-- /gojo-315-ult -->

<!-- gojo-316-anim -->
## Update 316 (2026-10-20): idle and M1 rework after the owner's Play review

Owner feedback on 315, from the lead's live test: "Rework his idle animation he's leaning back. Rework his M1 animations, they're lazy looking and terrible kicking and punching." Only the idle and the M1 chain changed (`GojoClips315`, rebaked from `Blender/Gojo315/kit/gojo_kit.py`; v1 script kept as `gojo_kit_v1.py`). The clip names are unchanged, so no code changed. Backups: `UltimateBackups/GojoClips315_pre316` and `GojoKitPreview315_pre316`.

**References used (inspected):**
- [R6 crouches and kicks owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).
- The Combat Animation Studies [Claude combat brief](../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Claude%20combat%20animation%20brief.md) and Production Lab 01 (punch: support story, chest commitment, a recovery that isn't a reversal) and 02 (rigid-leg kick: support witness, chamber shape, re-plant event).
- Evidence sheets viewed: `WAvVdlrHAKA-kick-sheet-00` (Hwoarang, 39.5–41.4 s: knee chamber, support leg straight, torso leaning back with the leg at full reach, re-plant) and `Zc-yMi05vBA-punches-sheet-00` (Steve Fox, 37.5–38.9 s: rear foot drives, chest over the front knee, arm fully out, guard kept).
- Owner rules: "Injustice in Roblox form", combat "boom boom bam" (short beats, no slow motion).

**Idle (Gojo315_Idle).** Torso upright and a hair forward of neutral (was 6° back). Hands in pockets, held only a little behind the body. Weight on the right leg with a 0.1-stud hip shift. Head level with a slight tilt. Breathing only.

**M1 chain.** The server checks the hit from 0.075 to 0.185 s, so every contact sits inside that window. The off hand comes out of the pocket into a loose open guard for the chain; M4 returns him to the pockets.

| Clip | Strike | Contact | Contact witness error | Max joint step | Sole drift |
|---|---|---|---|---|---|
| Gojo315_M1 | lead palm strike (left): chest coils left, then the left shoulder drives; 0.6-stud lunge with planted feet | 0.10 s | 0.10 studs | 61° (strike frame) | 0.019 |
| Gojo315_M2 | rear cross (right): hips and shoulders turn about 50° left; the recovery loads the kick (chest coiled right) | 0.11 s | 0.10 | 51° (strike frame) | 0.003 |
| Gojo315_M3 | right roundhouse, planted on the left foot: chamber, hips swing 80°, torso leans back, arms swing opposite, 2-frame hold on the ribs, re-chamber, the foot lands where it left | 0.16 s | 0.11 | 56° (retraction) | support 0.029 |
| Gojo315_M4 | two-finger flick launcher: a sink, then a full-body rise and drive up the launch line, the off arm thrown back, back into the pockets | 0.11 s | 0.19 | 62° (strike frame) | 0.003 |

Kick standard: the roundhouse anticipation is M2's load (0.17–0.35 s) plus a 0.06 s chamber, so 0.24 s when chained. Root yaw changes 80° in the 0.16 s before contact. The support foot slides at most 0.029 studs over the whole kick. Recovery is 0.22 s to a guard on the original foot spot. The seams between chained clips at the server's 0.37 s swing are at most 11° and 0.05 studs.

**Limits:**
- Contact is authored for an opponent about 3.1 studs away (R6 arms are 1.6 studs). Closer or farther targets get a fully extended limb aimed at the 3.1-stud point.
- Strike frames step up to 62° per frame at 30 fps, because the server window allows only 2–3 strike frames. The game's animator smooths them.
- The anticipation of M1 and of the first chained hit is 1–2 frames (the 0.075 s server window). If M3 is entered without M2 (more than 0.7 s idle), its anticipation is only the 0.06 s chamber.

Stills, all in Edit mode: [v2 01a/b idle side and 3/4](Media/Gojo%20315), v2 02–05 M1–M4 contact (side and behind the shoulder), and `Compare/v2 01, 03, 04`. Still needs the lead's Play check: the chain at real speed, the animator's blend into and out of each swing, and bots.
<!-- /gojo-316-anim -->

<!-- gojo-316-ult -->
## Gojo 316: the long cut of the T ultimate (38 s, all energy non-mesh)

The owner's feedback after the lead's 315 Play test: "no remake using non mesh vfx and make the cutscene longer, and improve the quality and make it better and cooler". Then: "remove the finger stuff from the cutscene, dont add finger models", and "hollow purple doesnt look purple...". The lead saw the following live: S2 was good; the Void was dark and murky; Purple read as a dark hole; the shatter read unclearly. The new shot list is in [the brief, section 5](../../01%20Cutscenes/Production%20Guides/Gojo%20makeover%20-%20director%20prompt.md#5-part-b-t-ultimate-domain-expansion-unlimited-void).

- **Config:** `UltimateConfig101.Heroes.Gojo` = UNLIMITED VOID, Duration 38, AuthoredDuration 38, ImpactAt = DamageAt = 30.2 (was 24 / 18.2). One damage event, at Purple contact. The HOLD310 flow is unchanged.
- **Animation:** `Blender/Gojo315/ult/anim/gj_anim316.py` produces `out/GojoCine316.lua` (1140 frames), split into `GojoData315`'s 4x3 row modules. New beats:
  - three stopped strikes (a jab, a hook, a cross);
  - the Blue pull with dragged feet, the collapse, then a point-blank Red, a launch, a skid and a kneel;
  - a longer domain opening: a dolly zoom, a push-through and the splash page;
  - a second page of panels, a 5-step walk and a longer incantation.

  Bake checks:
  - Joint steps over 30 degrees per frame: 3 for Gojo and 4 for the target, all 31-34 degrees, on strike windups and flick snaps.
  - Planted-foot drift: at most 0.048 studs per frame.
  - The lens never comes within 0.3 studs of an actor.
- **Non-mesh:**
  - The 315 dome panes, the Ball-part spheres and the trench Neon strips are gone.
  - The Void is a painted nebula cubemap sky swap, plus far and mid star fields, motes, nebula flipbooks, 8 swirl streams, a push-through tunnel and 22 swirling stream beams.
  - Each orb (Blue, Red, the Blue pull, Purple) is a stack of sprites (core, rim, swirl flipbook, distortion rings) with helix Trails.
  - The path of light is three Beams over the dark groove (a set piece).
  - The fracture is jagged crack-texture Beams random-walking over a virtual sphere from the hit point.
  - The shatter is particle shards (a 2x2 glass flipbook, random cell) plus glitter.
- **Purple colour (owner note):** the core texture is now saturated violet (#B04DFF to #8A2BE2) with deep #4B0082 edges and a thin hot pink-white rim, with violet swirl, rings, trail and sparks. Red and blue appear only as thin fading helices and as the two inflow spirals at the birth.
- **No finger models (owner note):** the two cinematic finger parts and the part-built mudra hand are removed. The S5 mudra panel now shows his own double's raised arm and face from below. S2 keeps the eye reveal; the blindfold rides up with the R6 left-arm pose.
- **Textures (PIL, abstract only, no text):**
  - sky Ft/Bk/Lf/Rt/Up/Dn: `140185511694995`, `107849137803677`, `81594203889523`, `106910024649149`, `84626913306717`, `133706160399484`
  - nebula 4x4: `125926494817844`
  - Purple core: `74801605246395`
  - crack strip: `100170681739154`
  - shards 2x2: `119285927218097`
  - stream strip: `72426015472579`

  Source: `Blender/Gojo315/ult/tex/gj316_make.py`.
- **Backups:** `UltimateBackups/*_pre316` for GojoChoreography315, GojoStage315, GojoFX315U, GojoDirector315, GojoData315, UltimateConfig101, CinemaCues264 and UltimateClient101.
- **Edit-mode checks:**
  - a full 0-38 s step at 0.1 s with no errors;
  - lights at most 3 at once, brightness at most 2.0;
  - Bloom Threshold 1.25;
  - ReducedFlashes at contact gives no impact frame and a vignette pulse instead;
  - teardown leaves nothing behind;
  - all CinemaCues events exist in the data;
  - no plugin-only writes, no mid-line comments.
- **Not verified:** Edit-mode stills of the 316 Void, Purple and erasure. The Studio 3D viewport stopped rendering during this pass: every capture came back as a uniform dark frame, even on the lobby map after teardown. At the time, the owner's Roblox player window was in front of Studio and the Training Grounds Blender job was using the CPU. Fps is unmeasured for the same reason. The lead's Play test is the first visual check of 316.
<!-- /gojo-316-ult -->

<!-- gojo-317-purple -->
## Update 317 (2026-10-20): Hollow Purple made purple
Owner: "hollow purple doesnt look purple". In `GojoFX315` (backup `UltimateBackups/GojoFX315_pre317`), the reused red and blue mesh helix shells are dropped, at the birth and in flight. The mass is now non-mesh `violetMass` layers. From back to front:
- a deep #4B0082 halo;
- a churning violet flipbook body (#B04DFF → #8A2BE2 → #4B0082);
- a #B04DFF/#8A2BE2 core with a small pale-violet centre;
- a thin pink-white rim (#FFA8EC).

LightEmission is capped at 0.85 or below, with no Lighting or Bloom changes. Red and blue remain only as the two hand orbs before the merge and as thin fading wisps. The trail, the carved trench (#4E1E8A) and the dust walls and late dust are tinted violet. The light and the contact ring are #8A2BE2.

Edit-mode check, with harness emitter coverage weighted by area × rate × life: birth is 86% purple (red 7%, blue 7%), flight is ~100% purple, with no meshes. Stills were **not** captured, because the Studio viewport stopped rendering during this pass. The lead's Play check is needed.
<!-- /gojo-317-purple -->

## 317 - one head in the cutscene (2026-10-20)
- Cause: Gojo's costume has a classic skin Head piece (AuthoredWardrobe089.Head, Head mesh x1.25) the same size as the Baki head mesh; in cutscene close-ups it pokes out under the face. Also, panel doubles were cloned after the main double had hidden the live decals, then a name-keyed copy ('Head/face', two of them) put values back.
- Fix (CinematicActors104): later doubles clone the live look, Reveal restores live values, per-part live LTM hides carry over (not first-person), and Gojo's doubles hide the skin Head piece. GojoDirector315's unhide is now a no-op. Gameplay look unchanged.
- Checked by code (viewport dark): S1/S2/S5/S7/S8/S9 doubles show only face mesh, hair, collar; no textured face decal. Other heroes' doubles identical to before (Batman, Superman, Goku, Luffy, Kunigami, Homelander); Sukuna 314 preview, Wonder 266 and Batman 257 runs OK.
- Backups: UltimateBackups.CinematicActors104_pre317, GojoDirector315_pre317.

## 318 - face z-fighting + richer Void (2026-10-20)
- Z-fighting: the pair was the costume's classic skin Head piece (Head mesh x1.25, ~1.2 studs) and the Baki head mesh (MeshSize 1.20^3), coplanar. Already hidden on every double by the 317 CinematicActors104 fix; code check at S2, S5, S7, S8, S9, S12 on all four Gojo doubles: one head surface (face mesh), hair, collar, zero face decals with content.
- Background (GojoStage315, all non-mesh): 4th star shell, twinkle sparkles, magenta + cyan nebula layers at different drift speeds, 3 spiral galaxies (gj318_galaxy, rbxassetid://116722989213982) turning slowly, 3 slow-turning beam rings of flowing light, crystal fragments, faint glyph rain on a far curtain, lens-locked bokeh + light streaks ~38 studs behind every close-up. Lighting guard parks late map skies; Void atmosphere thinner (0.10).
- Budget in the Void: 20 emitters, ~2.5k live particles (mostly star dots), 76 beams, 1 light. Viewport rendered blank, so verified by code. Backup UltimateBackups.GojoStage315_pre318.
