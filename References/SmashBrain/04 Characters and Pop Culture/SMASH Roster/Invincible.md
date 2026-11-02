---
title: "Invincible"
tags: [hero, other]
aliases: [Invincible]
---
# Invincible

## Identity
- Franchise: Invincible
- Internal id: `Invincible`
- In-game display name: Invincible
- Role/title text: RELENTLESS FLYING FIGHTER
- Colour: RGB 251, 210, 67
- Duel mode style (DuelCatalog158): Flying punches, relentless body pressure, and brief resolve.

## Stats
- Health: 235 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Flying Cross | A committed flying punch closes distance and knocks the enemy back. | see description | 9 |
| C | Relentless | A close uppercut, body shot, elbow and hammerfist sequence. | see description | 14 |
| V | Unbroken | Recover 16 health and brace for reduced damage while preparing a heavy counterstance. | see description | 20 |
| G | Meteor Justice | Fly a steep arc and crash down in a double-fist crater strike. | see description | 25 |
| RMB | Air Brake | Burst forward through the air, then visibly brake with both arms. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Air Brake. Burst forward through the air, then visibly brake with both arms.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- Blue Suit Invincible (Epic, 1050 price): The black-and-blue alternate uniform with fitted goggles and swept hair. Source: Skin134.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: ExpansionCatalog089

## Ultimate cutscene v279 "Meteor Justice" (2026-10-17, live)
- 40 s, damage at contact 32.00. Downtown intersection in daylight. Beats: duck + Flying Cross with a sonic boom, Air Brake landing, Relentless four-hit combo into a car (dents), counter + stagger, Unbroken brace + catch + throw, three sky hits with boom rings, street knockdown, climb above the towers (y 381) with a boom cone, 0.4 s apex hold, accelerating dive into a crater strike, rise and breath. No gore.
- Files: `Blender/Invincible279/` (contract, out/InvincibleCine279.lua, env IN279_*, game/). Studio: `InvincibleDirector279`, `Invincible279Data`, `Invincible279Assets`; cues `CinemaCues264.Invincible279`.
- Unverified: normal-speed motion and real-avatar playtest (see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)).

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Invincible.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

<!-- kit-324j -->
## Upgrade 324j (2026-10-24): moveset animation and VFX
New hovering clips for M1 x4, Flying Cross, Relentless, Unbroken, Meteor Justice and Air Brake, and non-mesh air / impact effects; damage and cooldowns unchanged. Design, beat sheets, layer tables and budgets: [Upgrade 324](Invincible/Upgrade%20324.md). Status: installed in Studio (Edit, not saved) 2026-10-24; kill switch `HeroMotion324J` attributes; Play test pending. Ctrl+S, then Publish.
<!-- /kit-324j -->

<!-- kit-324p -->
## Rework 324p (2026-10-24): new moves
Sonic Clap (X, zoning), Viltrumite Barrage (C, combo extender), Still Standing (V, counter / second wind), Ground Zero (G, grab-fly-slam, the only knockdown), Supersonic Burst (Q, 3D flight burst); new M1 chain. Damage per cooldown cycle 98 % of 324j. Kill switch `HeroMotion324J.Invincible324p=false` returns the 324j kit. Details: [Upgrade 324, Rework 324p](Invincible/Upgrade%20324.md#rework-324p-2026-10-24-new-moves). Studio Edit only, not saved; Play test pending. Ctrl+S, then Publish.
<!-- /kit-324p -->
