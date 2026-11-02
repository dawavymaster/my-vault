---
title: "Ash Ketchum"
tags: [hero, anime]
aliases: [AshKetchum]
---
# Ash Ketchum

## Identity
- Franchise: Pokemon
- Internal id: `AshKetchum`
- In-game display name: Ash Ketchum
- Role/title text: PIKACHU'S PARTNER
- Colour: RGB 255, 219, 63
- Duel mode style (DuelCatalog158): Pikachu strikes from midrange while Ash manages spacing.

## Stats
- Health: 210 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 7

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Thunderbolt | Pikachu leaps off your shoulder, cheeks crackling, and looses a jagged Thunderbolt at the enemy under your sights (up to 60 studs): 26 damage and a brief slow. Then it hops back. | 26 | 10 |
| C | Quick Attack | Pikachu zigzags down a 20-stud lane in a white streak, slamming into every enemy in the way once for 24 damage, then bounds back to you. | 24 | 13 |
| V | Iron Tail | Pikachu flips high over the enemy in front of you and brings a gleaming steel tail down on them: 28 damage that pops everyone nearby into the air. | 28 | 15 |
| G | Thunder | Hold to aim. Pikachu leaps onto your cap and overloads: the sky darkens over the marked circle, three quick bolts strike enemies inside, then one colossal column of lightning hits the whole circle (44 damage in all). | 44 | 28 |
| RMB | Dodge Roll | Dive into a combat roll of about 12 studs: sideways or back if you're moving that way, otherwise forward. Pikachu clings on, and the first instant can't be hit. | see description | 6 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Dodge Roll. Dive into a combat roll of about 12 studs: sideways or back if you're moving that way, otherwise forward. Pikachu clings on, and the first instant can't be hit.

## Ultimate
- Name: TEN MILLION VOLT THUNDERBOLT
- Duration: 30 s
- Damage: 100 at 24.3 s (impact at 24.3 s)
- Config: UltimateConfig101

**Beats:**
- 1.0 Pikachu hops down; 1.75 first line.
- 5.2 and 6.6 Quick Attack hits; 10.0 Iron Tail.
- 13.6-14.3 the cap goes onto Pikachu; 15.6 Z-ring.
- 17.0 charge; 21.7 peak; 22.3 release; 24.3 impact and damage.
- 26.55 Ash catches Pikachu; 28.6 "That's my partner."; 30.0 end.

**Effects:** AshFX188: BoltSheath, BoltHead (14 sparks), TailArc replacing the Trail, StarGlint.

**Modules/director:** AshDirector188, AshChoreography188, AshFX188, AshSet188, AshSound188, AshPikachu188, CineSet132.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Open review items: Ash's near arm blocks the bond shot; hit 2 lands on top of the enemy's head; deliberate screen-direction flip at 24.6; Pikachu's legs overlap Ash's forearm at 26.8-27.2; Pikachu is small in wide shots; clothes don't react to the charge; voice is text-to-speech stand-in audio. The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134A, Catalog135D, Cues135D, Duel170H08, Motion134A, Motion135D

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)
- 2026-10-11: ultimate animation smoothed in the Choreography188 module (twitch fix, see Timeline).


## Research session 8 — 2026-10-15

Official Ash/Pikachu clip lgQ8QhgK8l0 was discovered, but the downloader reported unavailable. It was not visually reviewed. [Access record](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Records/session8_access_limits.json). Existing 30-second ultimate and 24.3-second impact remain unchanged; historical catch/framing concerns still require live comparison.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Ash%20Ketchum.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
