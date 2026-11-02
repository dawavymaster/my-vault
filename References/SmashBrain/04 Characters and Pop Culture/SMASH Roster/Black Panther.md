---
title: "Black Panther"
tags: [hero, marvel]
aliases: [BlackPanther]
---
# Black Panther

## Identity
- Franchise: Marvel
- Internal id: `BlackPanther`
- In-game display name: Black Panther
- Role/title text: Vibranium predator
- Colour: RGB 156, 84, 220
- Duel mode style (DuelCatalog158): Pounce pressure, claw strings, and a deliberate kinetic counter.

## Stats
- Health: 225 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Pounce | Coil low and pounce toward your aim, raking whatever you land on. | see description | 8 |
| C | Claw Flurry | Five rapid claw rakes while stepping forward. The last rake throws the target back. | see description | 12 |
| V | Vibranium Dash | Dash straight through enemies. Everyone you pass is marked and the marks burst a moment later. | see description | 14 |
| G | Panther's Hunt | Hunt one enemy: pounce on them from three directions, then drop from above to pin them. | see description | 25 |
| RMB | Kinetic Release | Passive: every hit you take charges your vibranium suit with kinetic energy (it flashes violet). Release it all as one burst around you - the more punishment you've absorbed, the bigger and harder it hits. | see description | 14 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Kinetic Release. Passive: every hit you take charges your vibranium suit with kinetic energy (it flashes violet). Release it all as one burst around you - the more punishment you've absorbed, the bigger and harder it hits.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133A, Catalog135A, Cues135A, Duel170H02, Motion133A, Motion135A

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Black%20Panther.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v271 "Panther's Hunt" (2026-10-17)
- 40 s, live (UltimateConfig101 BlackPanther profile PANTHER'S HUNT, damage 32.00; V132 BlackPanther=PantherDirector271). Night Wakandan jungle platform with waterfall and violet vibranium veins (BlackPanther271Assets Jungle 173 / FX 57).
- Beats: suit absorbs the punch, nano-helmet closes, counter-rake ("Wakanda forever.") -> silent branch drop, three-point landing -> claw flurry (4 rakes + throw), absorbed hits charge the suit, flip kick, wall-run + backflip rake -> three Vibranium Dashes through the foe, marks burst -> Kinetic Release dome -> Panther's Hunt: pounces from left tree, right tree, behind, then drop-pin 32.00 with violet ring + stone cracks -> helmet retracts, salute, "You are not worthy.".
- Built with the fluidity rules from the start: 0 joint pops for both actors. Previewed release + pin.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Black%20Panther%20-%20poised%20pounces%20and%20kinetic%20punctuation.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/05%20Character%20identity%20survives%20the%20same%20movement%20problem.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->
