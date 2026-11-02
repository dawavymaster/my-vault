---
title: "Joker"
tags: [hero, dc]
aliases: [Joker]
---
# Joker

## Identity
- Franchise: DC
- Internal id: `Joker`
- In-game display name: JOKER
- Role/title text: CHAOTIC TRICKSTER
- Colour: RGB 169, 106, 234
- Duel mode style (DuelCatalog158): Cards poke while gas and hidden explosives establish traps.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Royal Flush | Three giant cards fan out in front of you, then hunt the target. | see description | 11 |
| C | Laughing Gas | Hold to aim, release to lob. A 14-stud laughing gas cloud lingers for five seconds. | see description | 17 |
| V | Crowbar Ambush | Rush up to 17 studs toward your aim and swing the actual crowbar three times. 28 total damage and a short final knockdown. | 28 | 14 |
| G | Last Laugh | Five chattering jaws sprint at the target in quick succession. | see description | 30 |
| RMB | Curtain Call | Slip sideways behind a puff of colored smoke and leave a decoy jack-in-the-box. | see description | 11 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Curtain Call. Slip sideways behind a puff of colored smoke and leave a decoy jack-in-the-box.

## Ultimate
**Current (2026-10-16): v261 "THE LAST LAUGH" (new, 40 s)**: 100 damage at 32.00 s (spring glove from the clown mouth). Source: [CONTRACT.md](../../../Blender/Joker261/CONTRACT.md).
- Beats: jack-in-the-box 0.45, tap 1.15 ("Why so serious?"), carnival 2.4, cartwheels + bow, crowbar 7.45-8.4 + golf swing into a booth 10.5, Royal Flush cards 12.3-15.4, laughing gas 16.95-20.1, hall of mirrors with 8 decoys 21.3-24.6 (joy buzzer, cane trip), coaster ride 25.0, chattering jaws 27.3-30.45, glove 31.8 -> contact 32.0, confetti + fireworks, bow 35.05, cover 39.5.
- Modules: JokerChoreography261 / JokerStage261 (Joker261Assets.Funhouse) / JokerFX261 / JokerDirector261 (8 decoy doubles) + Joker261Data. Config: Joker profile cloned from Deathstroke, retime 40/32; client V132.Joker. Backups *_pre260. QAUlt188 OK; preview checked (mirror hall, glove finale).
- 2026-10-16: v261 "The Last Laugh" (40 s) in production, not live. Animation + camera data: `Blender/Joker261/out/JokerCine261.lua` (source `Blender/Joker261/anim/joker_anim.py`, camera `jk_camera.py`, previs `anim/previs/final_beats.png`). Beats: jack-in-the-box Curtain Call + shoulder tap, cartwheels and a bow, crowbar combo with a golf swing into the bottle booth, 8 whirling giant cards, laughing gas and a dance, hall-of-mirrors reflections, joy buzzer and cane trip, coaster ride, five wind-up jaws, spring glove out of the clown mouth (the only damage, 32.00, 2-frame hit-stop), bow in the confetti.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, ExpansionCatalog089, Motion097

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Joker.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author (owner: twitchy/footwork/too fast): one retime map keeps all tracks in sync; body shakes slowed, head kicks eased, 720 twirls -> 360, walk-off 540 spin fixed to a true 180 turn; planted steps in dance/jig/strut/sneak; jaws 5 -> 3 chomps; jack-in-the-box, crowbar, cards, golf slowed; contact 32.00 unchanged. Joint steps >30 deg 210/136 -> 79/60, sliding feet 284/201 -> 94/85 frames (not yet at the hard thresholds). Installed live; old data in ServerStorage.Joker261Data_prefluid.
