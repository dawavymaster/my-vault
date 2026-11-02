---
title: "Venom"
tags: [hero, marvel]
aliases: [Venom]
---
# Venom

## Identity
- Franchise: Marvel
- Internal id: `Venom`
- In-game display name: Venom
- Role/title text: SYMBIOTE PREDATOR
- Colour: RGB 157, 151, 199
- Duel mode style (DuelCatalog158): Long tendril pulls threaten close bites and symbiote eruptions.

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
| X | Tendril Harpoon | A barbed tendril lashes out at the enemy you're looking at (up to 27 studs), yanks them in, and you rake them with both claws. | see description | 11 |
| C | Symbiote Spikes | Curl up, then the symbiote bursts out of you in a burst of spikes, impaling everyone within 8 studs. | see description | 13 |
| V | Feast | Grab the enemy in front of you and bite. The meal heals you for 12. Missing the grab refunds half the cooldown. | see description | 16 |
| G | We Are Venom | The symbiote erupts into a storm of tendrils that lash everything within 12 studs four times, then hurl them into the ground. | see description | 28 |
| RMB | Web Swing | Shoot a symbiote web-line at the surface under your crosshair and swing up to 26 studs toward it. | see description | 8 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Web Swing. Shoot a symbiote web-line at the surface under your crosshair and swing up to 26 studs toward it.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134B, Catalog135F, Cues135F, Duel170H12, Duel170H13, Duel170H_SpiderMan, Motion134B, Motion135F

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Venom.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v273 "We Are Venom" (2026-10-17)
- 40 s, live (UltimateConfig101 Venom profile WE ARE VENOM, damage 32.00; V132 Venom=VenomDirector273). Rainy night rooftops with a church spire (Venom273Assets Rooftops 788 / FX 59).
- Beats: punch absorbed, tendril harpoon yank ("We are hungry.") -> drop from a water tower -> claw rakes, tendril trip, counter, backhand -> foe flees across a gap, two web swings -> symbiote spikes (stop short), jaw-roar in the foe's face (no bite), hurl into the AC (dents) -> tendril storm: 4 lashes ~0.6 s apart, lift, slam 32.00 with roof cracks + shock ring -> "We are Venom.".
- No gore. Install fix: tendrils read as pale striped tubes -> mesh rim strips hidden, black Beam body dominant with a thin faint pale rim (glossy symbiote look).
