---
title: "Battle Beast"
tags: [hero, other]
aliases: [BattleBeast]
---
# Battle Beast

## Identity
- Franchise: Invincible
- Internal id: `BattleBeast`
- In-game display name: Battle Beast
- Role/title text: THRAGG'S RIVAL
- Colour: RGB 223, 201, 155
- Duel mode style (DuelCatalog158): Mace reach and bloodlust; huge swings need deliberate spacing.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 10

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Skullsplitter | Raise the mace high in both hands and bring it down in a crushing overhead blow that craters the ground. | see description | 11 |
| C | Lion's Roar | A deafening roar: a cone of sound that stuns and shoves back everyone in front of you and blows the debris away. | see description | 13 |
| V | Bloodlust | Give in to the battle frenzy: for 8 seconds you hit 20% harder and move 12% faster. Your eyes burn red. | see description | 18 |
| G | Worthy Adversary | Fall on the enemy in front of you with a three-blow mace combination, then finish with a two-handed smash that shatters the ground around them. | see description | 28 |
| RMB | Predator's Pounce | Pounce 20 studs toward your aim and land with a mace strike that batters everyone nearby. | see description | 8 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Predator's Pounce. Pounce 20 studs toward your aim and land with a mace strike that batters everyone nearby.

## Ultimate
- 2026-10-24: **WORTHY ADVERSARY (324)**, an 18 s cinematic T ("Clash in the Sun", staged after the comic clash with Thragg); see the section below.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134B, Catalog135F, Cues135F, Duel170H12, Motion134B, Motion135F

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Battle%20Beast.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

<!-- battle-beast-324-ult -->
## Ultimate 324 "WORTHY ADVERSARY" (2026-10-24, installed in Studio Edit, not saved)
- 18 s, ONE damage event at 9.30 (the haymaker, K-06). Beats: vault over the colosseum wall and a three-point landing on the mace head (the mace stays planted), the foe dives out of the sun, a wide pull-back as they rush in, 2.35 s of slow motion arcing into the comic splash, fists meet at 9.00, the haymaker wins at 9.30, a dust dome and a crater, the landing, the roar, the final image. No gore; non-mesh effects.
- The opponent is the actual target (any hero, scales 0.8–2.65); a Thragg target gets his line at the apex.
- Voice: his existing line "I was promised a true fight." (`HeroVO_BattleBeast_Ability2`; the 2026-10-17 note that he has no VO is out of date: batch 4 added five lines).
- Modules: `BeastChoreography324`, `BeastStage324`, `BeastFX324`, `BeastDirector324`; data `SS.OnDemand310.BeastData324`; set `BattleBeast281Assets` reused in place; cues `CinemaCues264.Beast324`; routed by `Cutscenes324` (CUTSCENE badge). Kill switch: `BattleBeast324 = false` on `UltimateConfig101`.
- Package: [Battle Beast Ultimate 324](Battle%20Beast%20Ultimate%20324/06%20Build%20log.md) (brief, ledgers of 2,683 notes, chapters C1–C8, reconciliation, build sheet, build log, Play checklist). Play test pending. Ctrl+S, then Publish.
<!-- /battle-beast-324-ult -->
