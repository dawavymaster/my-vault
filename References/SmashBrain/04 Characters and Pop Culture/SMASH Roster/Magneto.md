---
title: "Magneto"
tags: [hero, marvel]
aliases: [Magneto]
---
# Magneto

## Identity
- Franchise: Marvel
- Internal id: `Magneto`
- In-game display name: MAGNETO
- Role/title text: MASTER OF MAGNETISM
- Colour: RGB 186, 90, 245
- Duel mode style (DuelCatalog158): Metal volleys and compression traps reward controlling the middle.

## Stats
- Health: 225 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Ferrous Barrage | Rip four jagged shards of metal out of the ground. They orbit you once, then fire one after another along your aim: 7 damage each. | 7 | 11 |
| C | Iron Maiden | Scrap plates fly in and clamp around the enemy you're looking at (24 studs), lift them off the ground and crush: 26 damage, held for 1.2 seconds. Blocking resists the lift. | 26 | 14 |
| V | Polarity Shield | Spinning scrap surrounds you for 3 seconds: blasts from the front are deflected and you take 30% less damage. It ends in an outward burst for 12. | see description | 16 |
| G | Magnetic Cataclysm | Hold to aim. Girders and plates tear out of the marked circle into a magnetic storm that drags everyone to its centre for 1.6 seconds, then the whole mass collapses into a spike: up to 46. | see description | 28 |
| RMB | Magnetic Levitation | Toggle flight: ride the planet's magnetic field. Flight is short: land to recharge. | see description | 2 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Magnetic Levitation. Toggle flight: ride the planet's magnetic field. Flight is short: land to recharge.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135I, Catalog157, Cues135I, Duel170H18, Motion135I

## Ultimate cutscene v278 "Magnetic Cataclysm" (2026-10-17, live)
- 40 s, damage at contact 32.00. Steel shipyard at dusk. Beats: magnetic hold + fling, Ferrous Barrage (4 shards orbit + fire), Iron Maiden (plates clamp, no crush), Polarity Shield + burst, storm spiral (4.2 s) collapsing into a spike that erupts BESIDE the foe (no impaling).
- Files: `Blender/Magneto278/` (contract, out/MagnetoCine278.lua, env MG278_*, game/). Studio: `MagnetoDirector278`, `Magneto278Data`, `Magneto278Assets`; sound cues `CinemaCues264.Magneto278`.
- Unverified: normal-speed motion and a real-avatar playtest (see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)).

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)


## Research session 7 — 2026-10-15

[Magneto field effects and controlled gesture](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Magneto%20field%20effects%20and%20controlled%20gesture.md) adds 32 distinct inspected timestamp samples and original production guidance. Marvel Entertainment 2010 promotional Magneto spotlight, visibly in-development. Identity supported by character design and HUD; not current balance or Roblox architecture. Research only; no live game changes. Approved locomotion/UI and G-only stun/knockdown remain authoritative over conflicting older descriptions.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Magneto.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
