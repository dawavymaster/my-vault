---
title: "Blue Beetle"
tags: [hero, dc]
aliases: [BlueBeetle]
---
# Blue Beetle

## Identity
- Franchise: DC
- Internal id: `BlueBeetle`
- In-game display name: BLUE BEETLE
- Role/title text: SCARAB WEAPONS PLATFORM
- Colour: RGB 70, 176, 255
- Duel mode style (DuelCatalog158): Scarab cannon controls distance; blades punish approach.

## Stats
- Health: 220 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Plasma Cannon | The arm reshapes into a cannon, charges, and fires a plasma shot along your aim that explodes for 28 damage within 5 studs. | 28 | 11 |
| C | Khopesh Rush | Both forearms become curved energy blades: dash 16 studs along your aim and cross-slash whoever is there for 12 and 14 damage. | 14 | 13 |
| V | Sonic Pulse | The armour shrieks: a radial pulse deals 20 damage to everyone within 10 studs, shoves them away and stuns them for 0.6 seconds. | 20 | 15 |
| G | Khaji Da | The scarab takes over: back cannons and missile pods unfold and bombard your aim area (up to 40 studs) with a beam (3 x 6) and six missiles (4.7 each). | see description | 28 |
| RMB | Scarab Wings | Toggle flight: translucent beetle wings snap out of the armour. Flight is short: land to recharge. | see description | 2 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Scarab Wings. Toggle flight: translucent beetle wings snap out of the armour. Flight is short: land to recharge.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135K, Catalog157, Cues135K, Motion135K

## Ultimate cutscene v282 "Khaji Da" (2026-10-17, live)
- 40 s, damage at contact 32.00. Neon rooftop at night. Beats: armour auto-block + arm cannon plasma shot, scarab-wing glide landing, Khopesh Rush (blades grow, dash, two slashes), Plasma Cannon (0.8 s charge), Sonic Pulse, Khaji Da takeover (1.8 s back-cannon/pod assembly, rise on wings, lock-on, beam, six staggered missiles, final blast), weapons fold, landing.
- Files: `Blender/BlueBeetle282/` (contract, out/BeetleCine282.lua, env BL282_*, game/). Studio: `BlueBeetleDirector282`, `BlueBeetle282Data`, `BlueBeetle282Assets`; cues `CinemaCues264.BlueBeetle282` (VO: "Sonic pulse!", "You will cease to exist.").
- Unverified: normal-speed motion, real-avatar playtest (see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md)).

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Blue%20Beetle.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
