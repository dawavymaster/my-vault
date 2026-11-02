---
title: "Iron Man"
tags: [hero, marvel]
aliases: [IronMan]
---
# Iron Man

## Identity
- Franchise: Marvel
- Internal id: `IronMan`
- In-game display name: Iron Man
- Role/title text: ARMORED TECHNOLOGIST
- Colour: RGB 87, 210, 255
- Duel mode style (DuelCatalog158): Alternating repulsors and missiles lead into a committed unibeam.

## Stats
- Health: 220 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Repulsor One-Two | Alternate palm repulsors, each with a sharp shoulder recoil. | see description | 8 |
| C | Shoulder Salvo | Deploy three detailed micro-missiles from alternating shoulder launchers. | see description | 14 |
| V | Repulsor Breach | Boost forward, brake hard, and discharge a close repulsor shockwave for 27 damage. | 27 | 20 |
| G | Unibeam | Charge, then steer a continuous Unibeam for 2.55 seconds. Damage follows the beam; cover stops it. | see description | 25 |
| RMB | Repulsor Flight | Hold RMB to fly toward your crosshair for up to 1.8 seconds. Aim to steer; release to brake. Maximum 68 studs. | see description | 8 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Repulsor Flight. Hold RMB to fly toward your crosshair for up to 1.8 seconds. Aim to steer; release to brake. Maximum 68 studs.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- War Machine Armor (Mythic, 1500 price): Segmented graphite armor, metal fasteners and the fitted silver faceplate. Source: Skin134.
- Silver Centurion (Legendary, 1200 price): Classic crimson and silver armor with a fitted helmet and separate limb plating. Source: Skin153.
- Mark I (Legendary, 1350 price): The riveted prototype: sculpted steel plating, welded seams and the original iron mask. Source: Skin153.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Duel170H_IronMan, ExpansionCatalog089

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Iron%20Man.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v265 "Unibeam" (2026-10-16)
- 40 s, live (UltimateConfig101 IronMan profile UNIBEAM, damage 32.00; V132 IronMan=IronDirector265). Night city plaza + high-altitude sky (IronMan265Assets City 902 / Sky 442 / FX 90).
- Beats: catch + point-blank repulsor ("Sorry, I'm in a hurry.") -> superhero landing, faceplate snaps shut -> repulsor one-two, dash hits, 6-missile Shoulder Salvo, Repulsor Breach -> grab and rocket into the sky, barrel rolls, sky hits, kick down -> nanotech blade + shield + cannon -> hover, arc-reactor charge rings, Unibeam 31.4 -> contact 32.00 drives the foe into the plaza wall, explosion -> faceplate opens, "I am Iron Man.", flies off.
- Modules IronMan265Data, IronChoreography265, IronStage265, IronFX265, IronDirector265; preview Blender/IronMan265/game/preview265.lua.
- Install fixes: chest reactor halved (was wider than the torso); open-visor mesh not shown (it floated above the head) - the faceplate just lifts away.
- Known: arc reactor/ helmet overlay may double up with the live Iron Man model; IM265 textures not uploaded (importer textures used).

- 2026-10-17 fluidity re-author: one retime map (crowded beats ~0.5 s apart, strike speed kept; lift-off/charge 1.35x faster to pay), barrel rolls 720 -> 360 with a capped spin rate (>= 15 frames), overlapping foe sky flip removed, 11-23 Hz jitter -> slow strain, one aim solution per strike, per-hit camera kicks removed (7 big impacts keep a push), planned steps (catch step, step-through palm, settle, backslash), foe lunges into the catch, rising slash is a boot-boosted lunge. Joint steps >30 deg 62/150 -> 2/0; foot slides 68/213 -> 1/1 frames; foe travel 7.6 -> 3.9 studs/frame. Data children now beam, camera, caster_1-3, missiles, target. Old data ServerStorage.IronMan265Data_prefluid.

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/07%20Iron%20Man%20-%20direct%20the%20weapon%20system.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

<!-- studio-mastery-session003 -->
Research route (not a moveset change): [Character identity must change the action plan](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/16%20Character%20identity%20must%20change%20the%20action%20plan.md) proposes distinct performances for the same obstacle. Current dated owner rules and verified live code override historical behavior in this note. No new animation implemented by this research session.
