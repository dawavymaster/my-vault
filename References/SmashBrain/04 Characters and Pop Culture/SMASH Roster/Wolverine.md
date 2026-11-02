---
title: "Wolverine"
tags: [hero, marvel]
aliases: [Wolverine]
---
# Wolverine

## Identity
- Franchise: Marvel
- Internal id: `Wolverine`
- In-game display name: WOLVERINE
- Role/title text: ADAMANTIUM BRAWLER
- Colour: RGB 250, 211, 78
- Duel mode style (DuelCatalog158): Claw lunges and multi-hit pressure use a short berserker window.

## Stats
- Health: 230 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Cross Fang | Jump and lunge 30 studs, crossing both claws into an X slash. 26 damage. | 26 | 14 |
| C | Whirlwind Claws | unknown | unknown | 18 |
| V | Berserker Focus | For 8 seconds: +25% damage, +3 movement speed, and heal 4 HP when an attack lands (at most once every 0.5s). | see description | 31 |
| G | Weapon X | unknown | unknown | 36 |
| RMB | Predator Leap | unknown | unknown | 15 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Predator Leap. Behaviour unknown.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- X-Force Wolverine (Legendary, 1100 price): Black and silver strike-team uniform with a fitted pointed cowl. Source: Skin134.
- Battle Suit Wolverine (Epic, 1150 price): Textured combat uniform with a fitted pointed cowl and sculpted facial details. Source: Skin153.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, Duel170H_Wolverine, HeroCatalog084, Motion097

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Wolverine.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v270 "Weapon X" (2026-10-16)
- 40 s, live (UltimateConfig101 Wolverine profile WEAPON X, damage 32.00; V132 Wolverine=WolvDirector270). Moonlit snowy pine forest with a frozen creek and a lab bunker (Wolverine270Assets Forest 141 / FX 40).
- Beats: shrugs off a punch, SNIKT, uppercut ("Bub.") -> drops from a pine branch -> claw flurry, tackle, roll, shrugs off a hit -> Cross Fang X-slash smashes him through a fallen log -> berserker roar, Whirlwind Claws -> claws scrape the ice, pounce, 6-hit barrage, double-claw drive 32.00 with ice cracks -> claws retract, "I'm the best there is at what I do.". Claw hits are sparks only (no gore).
- Queued for the fluidity re-author pass (foot slides ~1 stud at 12.0 and 29.7, whirl arm snap).

- 2026-10-17 fluidity re-author: one retime map (take-hit, uppercut windup, flurry burst, rising claw + tackle, X-slash ~2.1x, barrage + held accent get time; sniff, foe get-up, creek walk/scrape, ice stillness shortened), planned steps only (lunge step per strike, barrage regrouped by reach, foe running/stumble steps), one aim solve per strike, strike torso twist halved, whirl at a capped ~16 deg/frame, camera shake on big impacts only, 8 cuts moved off contacts. Joint steps >30 deg 130/71 -> 0/0; foot slides 44/30 -> 24/18 (worst 1.05 -> 0.16). Remaining: some claw strikes stop 0.15-0.44 short of the body. Old data ServerStorage.Wolverine270Data_prefluid.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Wolverine%20-%20compact%20claw%20pressure%20and%20deliberate%20recovery.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/04%20Manga%20action%20paths%20become%20honest%20claw%20trails.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/06%20Wolverine%20-%20pressure%20with%20readable%20recovery.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

<!-- studio-mastery-session003 -->
Research route (not a moveset change): [Character identity must change the action plan](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/16%20Character%20identity%20must%20change%20the%20action%20plan.md) proposes distinct performances for the same obstacle. Current dated owner rules and verified live code override historical behavior in this note. No new animation implemented by this research session.
