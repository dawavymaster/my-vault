---
title: "Sukuna"
tags: [hero, anime]
aliases: [Sukuna]
---
# Sukuna

## Identity
- Franchise: Jujutsu Kaisen
- Internal id: `Sukuna`
- In-game display name: Sukuna
- Role/title text: KING OF CURSES
- Colour: RGB 227, 77, 103
- Duel mode style (DuelCatalog158): Cutting projectiles and close slashes build toward a committed shrine.

## Stats
- Health: 225 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Dismantle | Flick two fingers: an invisible blade flies along your aim and cuts the first enemy it meets for 24 damage. It leaves clean cuts in whatever it hits. | 24 | 10 |
| C | Cleave | A gesture that adapts to the enemy in front of you (up to 14 studs): a lattice of five rapid cuts lands on them, 5 damage each. | 5 | 13 |
| V | Fuga | "Open." Shape a bow and arrow of fire in your hands, draw, and loose a flaming arrow that detonates in a huge fire blast: 30 damage in 8 studs. | 30 | 16 |
| G | Malevolent Shrine | Domain Expansion without a barrier: a shrine of skulls rises behind you and everything within 14 studs is shredded by relentless cuts for a second and a half (44 damage). | 44 | 28 |
| RMB | Predator Step | Flicker about 14 studs in a blink, leaving a red-black smear and an afterimage where you stood. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Predator Step. Flicker about 14 studs in a blink, leaving a red-black smear and an afterimage where you stood.

## Ultimate
- T: **MALEVOLENT SHRINE** (since 314, 2026-10-20). A 30 s cinematic: Domain Expansion without a barrier, the sure-hit cut flurry, then Fuga "Open". One damage event (100) at Fuga contact, 24.0 s. See [Update 314](#update-314-2026-10-20-t-ultimate-malevolent-shrine--open).

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134A, Catalog135D, Cues135D, Duel170H09, Motion134A, Motion135D

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Sukuna.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

<!-- sukuna-312 -->
## Update 312 (2026-10-20): ability VFX and animation overhaul

Owner request: "Improve Sukunas VFX and moves A LOT. Use references, dynamic effects, proper VFX, proper animations." Scope: X/C/V/G, the Q dash wake and an M1 4th-hit accent (the M1 animation itself is in M1Motion310 and was not edited). Damage, cooldowns, hitboxes and server timing are unchanged. Sukuna has no T ultimate (no UltimateConfig101 profile), so none was edited.

### Reference receipts
| Move | Reference viewed (review mode) | Taken |
|---|---|---|
| X Dismantle | Owner video "Sukuna Cutscene Showcase" (01 Cutscenes/References/cutscene-vfx/videos, 1.0-8.5 s at 4 fps, sampled frames); Plebarae "After Effects: Slash VFX Tutorial" (90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/WCWH8AnEvbI, 0-24 s, sampled); R053 Geri red slash sheet; web text describing Dismantle as invisible flying cuts | a two-finger flick; thin straight cuts with a white core, crimson body and black edge; the cut opens on the target, then tears; slits in surfaces |
| C Cleave | R061 xandervfx black-red orbital slashes sheet; web text (adapts to the target, close range) | open-palm strokes; a lattice that lands on the target and closes; a black-crimson crescent cage on the finisher |
| V Fuga | Ako Shiba "Sukuna's Fire Arrow (Fuga) VFX Showcase" (Media/7A9zOVOXX1M, 16.8 s at 2 fps, sampled); R054 Atif explosion sheet; web text (S2E17, "Open", the arrow becomes a towering fire pillar) | kindled hands; a flame bow from the extended hand; a slow draw to the chin; flash, fireball, ground ring, fire pillar, embers, smoke; cracks cooling from white-hot to black |
| G Malevolent Shrine | Owner showcase (seal pose over a red pool, red sky, red slash curtains); web text (Enmaten hand sign, a warped shrine with skulls and mouths, barrierless, constant cuts) | joined-hands seal; darkness rolling out; a blood pool with a crimson rim; constant cut flurry and crescents; a giant X finale; the existing part-built shrine kept as set dressing |

Limits: sampled frames only, no audio review. The anime itself was not viewed; Dismantle/Cleave/Shrine canon comes from text sources.

### What changed
- `ReplicatedStorage.SpiderCombat.SukunaFX312` (new): all ability VFX, non-mesh (Beams, Trails, ParticleEmitters/flipbooks on invisible carriers). Cut lines are pooled rigs (80 cuts, 40 surface marks) drawn as spindles (two half-beams per layer, wide in the middle, nothing at the tips). A screen-space slash plays on confirmed hits for the local caster or victim only; it is skipped with ReducedFlashes or HitFlash off. One FOV punch at a time, plus F.shake per hit. Installed by `Cues135D.Init` over the old part-built handlers, which stay as the fallback. It also drops the slash-wave and fire-arrow prop meshes from his projectile styles.
- `Motion135D`: the Dismantle, Cleave, Fuga and Shrine tracks are rebuilt (ready, load, strike, a 2-3 frame hold, follow-through, recovery) with planted feet. The lead sole is pinned through the root offset, the rear leg is aimed at its planted spot (rigid-leg solve), and Fuga's turn is a lift-and-plant step. Sampled at 30 fps: the largest joint rotation outside contact frames is 29.3 degrees per frame, and the lead sole drifts at most 0.05 studs. At Fuga's loose the lead sole sits about 0.1 studs above the ready baseline.
- `VFX181` / `VFXClient181`: `M.OWN={Sukuna=true}` skips the generic cast ring and generic hit stack on his abilities. His M1 keeps them.
- `DashFX191`: Sukuna's Q dash leaves two dark-crimson cuts along the path and a thin shadow puff.
- M1 4th hit (through the Hit cue, not M1Motion310): a red/black Dismantle-style cut through the target on the confirmed hit.

Backups: `ServerStorage.UltimateBackups/{Cues135D,Motion135D,VFX181,VFXClient181,DashFX191}_pre312`.
Edit-mode preview captures: [Media/Sukuna 312](Media/Sukuna%20312). These are sampled stills from a stepped-clock harness, not normal-speed playback.

### Not done / open
- No T ultimate exists for Sukuna. A cinematic ultimate would be a separate project. (Superseded: built in 314, below.)
- Duel mode (Duel170H09) still uses its own older Sukuna effects.
- A live playtest is still needed: see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md).
<!-- /sukuna-312 -->

<!-- sukuna-314 -->
## Update 314 (2026-10-20): T ultimate "Malevolent Shrine → Open"

Brief: [director prompt](../../01%20Cutscenes/Production%20Guides/Sukuna%20ultimate%20-%20director%20prompt.md). It is built like the Green Arrow 262 set: `SukunaChoreography314` / `SukunaDirector314` / `SukunaStage314` / `SukunaFX314` / `SukunaData314`, with `CinematicActors104` doubles. `UltimateService101` (HOLD310) owns timing, protection, the trip to the stage and back, and the single damage event. Clients only present. The run is 30 s, not the prompt's 18 s, because the prompt says to keep inside the game's norm (30–40 s; Atrocitus is 30 s with damage at 24). The shot list was rescaled to fit.

### Reference receipts
Sheets: `Blender/Sukuna314/ref/showcase_sheet.jpg` is the owner's "Sukuna Cutscene Showcase _ Roblox Studio" (`01 Cutscenes/References/cutscene-vfx/videos`), 0–11.75 s at 4 fps. `fuga_sheet.jpg` is Ako Shiba's Fuga showcase (`90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/7A9zOVOXX1M`), 0–16.8 s at 2 fps. Both are sampled frames, with no audio review. Canon text came from the daddyjim.com chapter 119 summary (no barrier, "painting on open air with no canvas", radius of nearly 200 m), otakusnotes "Mahoraga vs Sukuna" (domain after Dismantle is adapted to, cuts, then fire to finish) and sekaikokeshi.com "malevolentshrine" (names the Enmaten In as a Buddhist gesture; Mizushi is a Buddhist shrine with double doors; bones around it). The Fandom, Sportskeeda, The Mary Sue and The Review Geek fetches failed (402/403/405). The anime itself was not viewed, and no source describes the Enmaten finger layout. R6 has no fingers, so the sign is joined hands at the chest.

| Shot | Time (s) | Reference | Taken | Side-by-side |
|---|---|---|---|---|
| S1 cold open | 0–2.0 | showcase 1.0–1.25 (hard cut to black, then a face close-up) and 5.0 (eyes in black) | a black screen opening on a slit panel onto the eyes; markings glow; silence | [compare](Media/Sukuna%20314/Compare/S1%20cold%20open%20-%20reference%20vs%20capture.jpg) |
| S2 Enmaten | 2.0–4.4 | showcase 6.0–6.5 (low angle, hands joined at the chest against a red sky); sekaikokeshi (Enmaten In) | low-angle ECU on the joined hands; reverse suction of red energy; one heartbeat | [compare](Media/Sukuna%20314/Compare/S2%20Enmaten%20-%20reference%20vs%20capture.jpg) |
| S3 declaration | 4.4–6.4 | showcase 5.25–5.75 (radial red burst around the figure) | focus lines; brush title cards DOMAIN EXPANSION / MALEVOLENT SHRINE (伏魔御廚子 small); impact frame in black and red, never the reference's white inversions | — |
| S4 splash page | 6.4–11.0 | showcase 0–1.0 (tiny figure on a vast plain) and 1.5–2.0 (red pool and smoke at the feet); chapter 119 summary (no barrier) | high-angle crane with a dolly zoom; darkness floods from his feet (no dome); pool, skulls, the shrine tears up; crimson sky; Sukuna still | [compare](Media/Sukuna%20314/Compare/S4%20splash%20page%20-%20reference%20vs%20capture.jpg) |
| S5 the victim | 11.0–12.4 | prompt only (no clip found for the cheek cut) | Dutch-tilt close-up; a beat; one hairline cut on the cheek, then a flinch | — |
| S6 sure-hit flurry | 12.4–19.0 | showcase 2.5–4.75 (dense straight cuts across the target) and 7.0 (red vertical cut curtains); otakusnotes; 312 Dismantle recipe | Dismantle storm; Cleave lattice and X on the target; three manga panels (target / diced lantern / grin); props diced; one slow step forward | [flurry](Media/Sukuna%20314/Compare/S6%20sure-hit%20flurry%20-%20reference%20vs%20capture.jpg), [Cleave](Media/Sukuna%20314/Compare/S6b%20Cleave%20lattice%20-%20reference%20vs%20capture.jpg) |
| S7 "Open." | 19.0–23.45 | Fuga sheet 0–0.5 (kindled hands) and 1.0–8.5 (fire gathering); 312 V receipt (bow from the extended hand, draw to the chin) | hard stop and silence; flame bow and arrow form; small OPEN card; full draw held 1.85 s, the longest hold | [compare](Media/Sukuna%20314/Compare/S7%20Open%20-%20reference%20vs%20capture.jpg) |
| S8 release | 23.45–24.0 | Fuga sheet 9.0–9.5 (thin arrow streak across dark ground) | impact frame; camera whip; the arrow rides in with a heat wake | — |
| S9 detonation | 24.0–28.2 | Fuga sheet 10.0–15.0 (small flash, spiked fireball, column, radial streaks, ground ring, embers) | **damage at 24.0**; small orange-white flash; fireball; column into mushroom; shockwave; embers; extreme wide with the shrine in silhouette. The sheet's cyan flash at 10.5 was dropped (palette). | [column](Media/Sukuna%20314/Compare/S9%20detonation%20-%20reference%20vs%20capture.jpg), [wide](Media/Sukuna%20314/Compare/S9b%20extreme%20wide%20-%20reference%20vs%20capture.jpg) |
| S10 aftermath | 28.2–30 | showcase 8.0–10.25 (the world fades back to grey and he turns away) | domain dissolves; over-the-shoulder look back; cover fade at 29.5 | [compare](Media/Sukuna%20314/Compare/S10%20aftermath%20-%20reference%20vs%20capture.jpg) |

Edit-mode stills (stepped clock, not normal-speed playback): [Media/Sukuna 314](Media/Sukuna%20314), files 01–15 plus 12b (ReducedFlashes).

### Built
- **Data/animation:** authored in Blender 4.4.3 headless with `anim178_lib` R6 conventions, `bm_core` keys/bake (planted-feet rigid-leg solve), `lively` springs and `aim_limb` post-aims (`Blender/Sukuna314/anim/sk_anim.py`). It is baked at 30 fps (900 frames; caster, target and camera rows; 11 hard cuts) into `SukunaData314` plus 9 chunk modules. Eclipse and Moon have no scripted route; none was used and no round trip is claimed.
- **Metrics (last bake):** caster sole drift max 0.030 studs. Caster joint steps over 30°/frame: 2, both the deliberate release snap at 23.57–23.60 s (Right Shoulder, 34° and 30.4°). Target: 0 steps over 30°; sole drift max 0.075 studs at 13.2 and 13.37 s (stagger, wide shot). Camera steps over 4° outside cuts: 0.
- **Mesh VFX (owner override):** reused game meshes in `ServerStorage.OnDemand310.Sukuna314Assets.Reuse`: skull GR276_FlameSkull 97873003392298, pool Atrocitus188_Pool 101750795861673, crescents DS259_SlashGlow 91377855975918 / 110069095002580, fire shells Aang188_FireColumn 111702366392868 and FireTongue 102913893908843. The shrine (3 roofs, toothed maw, gums, throat glow, horns, skull ornaments) and the diced props are part-built for now. Blender versions are in `Blender/Sukuna314/out/SK314_FX.fbx`, **not imported**: shrine 7,790 tris (budget 8k), skull 390, crescent 272, fire shells, pool, lantern, pillar; 12,452 in total. The Stage and FX switch to them automatically once they are filed under `Sukuna314Assets.SK314.<Group>` with `Offset`/`Role` attributes.
- **Non-mesh:** 3-layer spindle Dismantle beams ("appear then tear"), Cleave lattice and X facing the camera, the cheek cut, under-eye markings, reverse-suction emitter, darkness wall, dust, shrine rubble, the flame bow, string and arrow (beams, trail, Kanada fire flipbook), heat shimmer, embers and smoke, crimson under-light, bone-white key light, the Fuga light. UI: letterbox and slit, focus and speed lines, brush title cards (Oswald Bold), three ViewportFrame manga panels, black-and-red impact frames, a red vignette pulse. Custom sky and Atmosphere. Every Lighting value is saved and restored.
- **Uploaded textures (PIL, no text):** fire 94456357321775, smoke 78415267974839, heat 91897774963477, cut 108185689465397; focus 86262054952249 / 133587383900167; speed 121369177449327; brush 98602034347866; vignette 73347925956974; sky Bk 81481604585064, Ft 85716239507476, Lf 71627028637955, Rt 131251830186182, Up 77049327173961, Dn 134431568219202.
- **Audio:** `CinemaCues264.Sukuna314` reuses the Sound135 bank: silence, then a heartbeat, the domain boom and void growl, the shrine avalanche, the cut hiss and vortex bed, hard silence, an inhale on "Open", the release, the explosion stack, a sonic boom. There is no voice line (no Sukuna recording).

### Changed
- New: `ReplicatedStorage.SpiderCombat.{SukunaData314 (+9 chunks), SukunaChoreography314, SukunaStage314, SukunaFX314, SukunaDirector314}`, `ServerStorage.SukunaPreview314` (Edit-mode harness), `ServerStorage.OnDemand310.Sukuna314Assets`. Sources are in `Blender/Sukuna314/game/`.
- Edited (tagged `-- 314:`): `UltimateConfig101` (Heroes.Sukuna: MALEVOLENT SHRINE, 30 s, DamageAt 24, Damage 100), `StarterPlayerScripts.UltimateClient101` (V132 table entry), `AssetStreaming310` (Sukuna314Assets), `CinemaCues264` (Q.Sukuna314). Backups: `ServerStorage.UltimateBackups.{UltimateConfig101,UltimateClient101,CinemaCues264,AssetStreaming310}_pre314`.
- X/C/V/G (SukunaFX312, Cues135D, Motion135D) are untouched.

### Acceptance status
1. Receipts and side-by-sides: above. S5 has no clip reference.
2. Metrics: above. There are 2 deliberate over-30° frames on the release; the target slides up to 0.075 studs for 2 frames.
3. Pacing: true silence 0–2.0 s and 19.0–20.95 s. Camera trauma is zero before 5.6 s and from 19.0 to 23.45 s. The full-draw hold (21.6–23.45 s) is the longest hold.
4. No white: the detonation flash is a small orange-white ball, and impact frames are black and red. With ReducedFlashes on, the impact frame becomes a red vignette pulse (still 12b). ReducedFlashes or Low graphics also shrink the flash and cut particles (read when the Director is built).
5. Cleanup: the Director restores camera, mouse, HUD, CoreGui, post effects and Lighting, and has a watchdog. Edit-mode teardown left nothing behind.
6. One damage event at 24.0 (`DamageAt` = `ImpactAt` = `events.contact`).
7. Recorded here and in the [Timeline](../../99%20Vault%20Administration/History/Timeline.md).

### Not done / open
- Play mode, multiplayer, a bot target, both released maps, audio and 60 fps are unverified. See [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md).
- There is no skip. No ultimate in the game has one (`UltimateService101`/`UltimateClient101` have none), and a local skip would desync HOLD310.
- The Blender meshes need an owner import: File → Import 3D of `Blender/Sukuna314/out/SK314_FX.fbx`, then filing into `Sukuna314Assets.SK314`.
- In Edit-mode previews, the shared Sound135 ids log "Asset type does not match requested type". They are used by every hero, so this is likely edit-mode-only noise, but it was not checked in Play.
<!-- /sukuna-314 -->
