---
title: "Green Arrow"
tags: [hero, dc]
aliases: [GreenArrow]
---
# Green Arrow

## Identity
- Franchise: DC
- Internal id: `GreenArrow`
- In-game display name: Green Arrow
- Role/title text: Trick-arrow marksman
- Colour: RGB 87, 194, 85
- Duel mode style (DuelCatalog158): Specialty arrows trade raw damage for clear spacing control.

## Stats
- Health: 205 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Explosive Arrow | A sticky arrow that clings to whatever it hits, blinks, then blows up. Get away from the beeping. | see description | 11 |
| C | Net Arrow | The head bursts into a weighted net. A direct hit pins the target in place; a miss leaves a net trap on the ground. | see description | 14 |
| V | Concussion Arrow | A blunt sonic head that bursts on impact, throwing everyone nearby away and stunning them for a moment. | see description | 13 |
| G | Arrow Storm | Hold to aim. Fire a flare straight up; a rain of arrows falls on the marked circle a moment later. | see description | 26 |
| RMB | Backflip Shot | Backflip away from danger and loose a quick arrow at the top of the arc. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Backflip Shot. Backflip away from danger and loose a quick arrow at the top of the arc.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133A, Catalog135A, Cues135A, Duel170H02, Motion133A, Motion135A

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Green%20Arrow.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v262 "Arrow Storm" (2026-10-16)
- 40 s, live (UltimateConfig101 GreenArrow profile ARROW STORM, damage 32.00; UltimateClient101 V132 GreenArrow=ArrowDirector262). Star City night rooftops (Arrow262Assets.StarCity/FX).
- Beats: sleeve-pin + "You have failed this city." -> water-tower perch, warning shot, zip-line chase to R2, volley, concussion arrow, bow-staff melee, net arrow, ricochet shot (short slow beat), explosive arrow, climb, flare, ARROW STORM on the marked circle -> contact 32.00, zip-line down, "Star City is mine.", hood.
- Modules: Arrow262Data, ArrowChoreography262, ArrowStage262, ArrowFX262, ArrowDirector262; preview Blender/Arrow262/game/preview262.lua (returns a function).
- Fixed on install: FX loop crash (ipairs), contact burst halved and green light 3->2 (was a full-screen green wash).
- Known: some kicks sink 0.3-0.5 studs into the foe, foot slide on the backpedal, the final close-up has the bowstring across the face; meta.storm end= key renamed stop= in game data (fix ga_main.py line 375 before any re-split).

- 2026-10-16 fluidity re-author: one retime map (more time for the opening flip, warning/zip shots, both bow-staff combos, hook-knee, tornado kick, ricochet->leapfrog->explosive; perch idle, full-draw hold and storm build-up shortened), net-struggle tremor and hit wobble removed, 23 per-hit camera shakes -> 6 pushes, hand pins fade, arm blends use shortest rotation, drawing hand travels to the nock, backpedal is now a turn-and-run, many planned steps; cuts moved off contacts. Joint steps >30 deg 585/168 -> 17/3; worst slide 0.93 -> 0.40. Remaining: combos ~0.37 s apart, string-hand gap during the warning-shot draw. Old data ServerStorage.Arrow262Data_prefluid.
