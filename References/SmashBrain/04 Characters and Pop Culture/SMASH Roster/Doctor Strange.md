---
title: "Doctor Strange"
tags: [hero, marvel]
aliases: [DoctorStrange]
---
# Doctor Strange

## Identity
- Franchise: Marvel
- Internal id: `DoctorStrange`
- In-game display name: DOCTOR STRANGE
- Role/title text: MASTER OF THE MYSTIC ARTS
- Colour: RGB 255, 169, 58
- Duel mode style (DuelCatalog158): Arcane projectiles, binding control, and a timed mystic shield.

## Stats
- Health: 210 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Bolts of Balthakk | Three rapid mystic bolts, one from each hand in turn. They lock onto whoever is under your sights. | see description | 10 |
| C | Crimson Bands | The Crimson Bands of Cyttorak whip out and bind the enemy you're looking at, rooting them in place. | see description | 15 |
| V | Shield of the Seraphim | Raise twin spell shields: take 35% less damage for 3.5 seconds, and the opening pulse knocks back anyone close. | see description | 18 |
| G | Eye of Agamotto | Hold to aim. Open the Eye and freeze time in the marked circle; when it snaps back, everything caught takes the hit at once. | see description | 28 |
| RMB | Cloak of Levitation | Toggle flight. The cloak lifts and carries you. | see description | 2 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Cloak of Levitation. Toggle flight. The cloak lifts and carries you.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133B, Catalog135B, Cues135B, Duel170H_DoctorStrange, Motion133B, Motion135B

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)


## Research session 8 — 2026-10-15

[Doctor Strange color roles and temporal staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Doctor%20Strange%20color%20roles%20and%20temporal%20staging.md). New session8 sampled film review. MCU Stephen Strange context from official Marvel page indexed text; direct page403. Research only; no live edits, additional damage, or new cinematic ultimate authorized. Approved locomotion/UI and G-only stun/knockdown remain authoritative.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Doctor%20Strange.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v272 "Eye of Agamotto" (2026-10-17)
- 40 s, live (DoctorStrange profile EYE OF AGAMOTTO, damage 32.00; V132 DoctorStrange=StrangeDirector272). Mirror Dimension: floating plaza, folding city panels, curled streets, upside-down city ring (DoctorStrange272Assets Mirror 329 / FX 79).
- Beats: sling-ring portal swallows the foe ("Let's take this somewhere else.") -> city folds, Strange floats down, Shields of the Seraphim -> Bolts of Balthakk, block + pulse bounces the foe off a folding wall -> Crimson Bands bind, lift, slam, floor folds into stairs -> foe breaks free, portal-step strikes -> Eye of Agamotto opens, mandala, TIME FREEZE (foe held mid-leap, world desaturated, debris hangs), Strange places 4 charges, snap -> everything hits 32.00 -> dimension unfolds, "Time is on my side.".
- 0 joint pops / 0 foot slides for Strange. Install fixes: FX asset lookup returned a 2nd value that filtered out every effect piece (fixed); daytime default sky -> night sky + violet haze.
