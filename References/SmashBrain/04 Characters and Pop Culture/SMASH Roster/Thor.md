---
title: "Thor"
tags: [hero, marvel]
aliases: [Thor]
---
# Thor

## Identity
- Franchise: Marvel
- Internal id: `Thor`
- In-game display name: THOR
- Role/title text: GOD OF THUNDER
- Colour: RGB 126, 219, 255
- Duel mode style (DuelCatalog158): Returning hammer lanes and lightning lead into a committed drop.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 11

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Mjolnir Throw | Hurl Mjolnir along your aim. It smashes through up to three enemies, then flies back to your hand - hitting anything in the way. | see description | 10 |
| C | God of Thunder | Call lightning into Mjolnir and loose it along your aim. It arcs to two more enemies near the first. | see description | 14 |
| V | Thunder Strike | Leap toward your aim with Mjolnir raised and slam down in a lightning shockwave. | see description | 15 |
| G | Call the Storm | Hold to aim. Raise Mjolnir to the sky: lightning rains on the marked circle, then one colossal bolt strikes its centre. | see description | 28 |
| RMB | Hammer Flight | Toggle flight, Mjolnir pulling you through the sky. | see description | 2 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Hammer Flight. Toggle flight, Mjolnir pulling you through the sky.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- Classic Thor (Legendary, 1100 price): Silver armor, flowing blond hair, a winged helmet and layered crimson cape. Source: Skin133.
- Gladiator Thor (Legendary, 1250 price): Asymmetric arena armor, sculpted winged gladiator helmet and beard. Source: Skin134.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133B, Catalog135B, Cues135B, Duel170H05, Motion133B, Motion135B

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)


## Research session 3 — 2026-10-15

[Thor identity and weapon-led motion](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Thor%20identity%20and%20weapon%20led%20motion.md) confirms sampled Odinson footage and proposes weapon-contact review. No moveset or animation change.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Thor.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v267 "God of Thunder" — animation data (2026-10-16, files only, not in Studio)

40 s ultimate authored in Blender: `Blender/Thor267/out/ThorCine267.lua` (generator `Blender/Thor267/anim/thor_anim.py`; set/FX by the set helper in `Blender/Thor267/out/TH267_*.fbx`). Beats: hammer block + uppercut on the live map → Bifrost to the Asgard cliff plaza → hammer combo, strap-twirl spin-up, throw that carries the foe through the smash arch (z +33) and returns to his hand → hammer flight into the sky set, sky hammer hits, meteor slam back onto the circle → God of Thunder chain lightning, Thunder Strike leap slam → Call the Storm (vortex over the marked circle, 10 staggered strikes, colossal bolt into Mjolnir) → leap-drive CONTACT 32.00 (2-frame hit-stop) → Mjolnir rests on the stone, "I am the God of Thunder.", recall catch, cover 39.5.
- Grip (right arm): `RightArm.CFrame * CFrame.new(0,-1,0) * CFrame.Angles(rad(75), rad(90), 0)` on the as-built TH267_Mjolnir mesh (head centre 1.95 below the grip, long head axis = mesh X). Tracks: hammer {inHand, pose, spin}, cape {flow, lift}, storm {charge, crackle}.

## Cutscene v267 "Call the Storm" (2026-10-16)
- 40 s, live (UltimateConfig101 Thor profile CALL THE STORM, damage 32.00; V132 Thor=ThorDirector267). Storm-wrapped Bifrost cliff plaza + storm-cloud sky (Thor267Assets Bifrost 155 / Sky 156 / FX 68).
- Beats: block + hammer uppercut, Bifrost column ("You're outmatched.") -> Bifrost landing burn, Mjolnir spin-up -> hammer combat, throw smashes the arch and returns -> Hammer Flight into the clouds, sky hits, slam down -> chain lightning, Thunder Strike -> raise Mjolnir, vortex, ten staggered strikes on the marked circle, colossal bolt -> contact 32.00 lightning dome -> hammer rests, "I am the God of Thunder.", recall.
- Install fix: contact dome capped smaller and more transparent (was a full-screen cyan wash).

- 2026-10-17 fluidity re-author: one retime map (recoveries get time, strikes keep speed), feet pinned in the two heavy exchanges with a planned step landing 1-2 frames before each hit, sky hits re-keyed 13.85/14.20/14.58 each with wind-up and recovery, lunges ease in over ~6 frames, high-frequency shakes -> slow sways, foe 370 deg get-up flip and Thor 180 deg one-frame flip fixed, cuts moved off contacts, per-hit camera kicks removed. Joint snaps 77/132 -> 6/3; crowded beats 6 -> 0. Remaining: 7 one-frame body bobs at foot lift/land, grab-drag overlap. Old data ServerStorage.Thor267Data_prefluid.
