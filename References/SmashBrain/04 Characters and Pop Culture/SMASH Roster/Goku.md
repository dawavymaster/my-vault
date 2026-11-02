---
title: "Goku"
tags: [hero, anime]
aliases: [Goku]
---
# Goku

## Identity
- Franchise: Dragon Ball
- Internal id: `Goku`
- In-game display name: GOKU
- Role/title text: MARTIAL ARTS SAIYAN
- Colour: RGB 255, 171, 82
- Duel mode style (DuelCatalog158): Kamehameha controls the lane; close rush and transmission change range.

## Stats
- Health: 220 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 10

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Kamehameha | Charge a Kamehameha, then steer its continuous beam for 1.95 seconds. | see description | 15 |
| C | Dragon Rush | Close the gap and deliver a punch, knee, and turning finish. Requires a nearby target. | see description | 16 |
| V | Solar Flare | A bright close-range flash briefly binds enemies in front of you and deals 8 damage. | 8 | 19 |
| G | Spirit Bomb | Hold G to gather; the Spirit Bomb grows above you while you move. Release to throw it at your crosshair. | see description | 33 |
| RMB | Instant Transmission | Blink rapidly toward an aimed position or beside a nearby enemy. Cover blocks the route. | see description | 13 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Instant Transmission. Blink rapidly toward an aimed position or beside a nearby enemy. Cover blocks the route.

## Ultimate
**Current (2026-10-16): v263 "LIMIT BREAKER" (new, 40 s)**: 100 damage at 32.00 s (Kamehameha contact). Source: [CONTRACT.md](../../../Blender/Goku263/CONTRACT.md).
- Beats: Instant Transmission 0.52 + back knee 1.18 ("Let's take this somewhere else."), wasteland 2.4, rush 6.0-10.0 (18 hits, afterimages), Dragon Rush 10.45-11.2, spire shatter 11.7, fly up, sky rush 13.4-15.9, slam crater 16.42, Super Saiyan power-up 17.0 / flash 18.4, Solar Flare 22.05, finish combo 22.7-24.6, Kamehameha stance 26.6, charge 27.2, fire 31.4, contact 32.0, mesa explosion 32.9, grin 35.1, power down 38.0, cover 39.5.
- Modules: GokuChoreography263 / GokuStage263 (wasteland + sky from Goku263Assets) / GokuFX263 (aura white->gold, SSJ hair, ki ball, layered beam, spire chunks, craters, lightning, solar flash, explosion dome) / GokuDirector263 (4-double afterimage pool) + Goku263Data. Config: Goku profile cloned from Deathstroke, retime 40/32; client V132.Goku. Backups *_pre263. QAUlt188 OK; preview checked (SSJ aura fixed to translucent gold, beam halos made translucent).

## Skins
- Super Saiyan Blue (Legendary, 1300 price): Sculpted cyan Saiyan hair, focused eyes and the orange training gi. Source: Skin134.
- Super Saiyan (Epic, 1000 price): Raised golden hair and the iconic orange-and-blue gi. Source: Skin134.
- Ultra Instinct (Mythic, 1500 price): Silver hair, battle-worn training attire and pale cosmic accents. Source: Skin134.
- Goku Black Rose (Legendary, 1400 price): Sculpted rose-colored hair, dark martial gi and crimson waist sash. Source: Skin134.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, Duel170H_Goku, ExpansionCatalog089

Related: [Heroes index](INDEX.md), [Anime heroes](Anime.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Goku.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: rush grouped into five bursts each closed by a held accent hit (rush 3.8 -> 4.77 s), sky fight and finishing combo slowed, spinning backfist -> straight backfist, foe flips 2 -> 1, 7-27 Hz trembling -> slow strain sway, per-hit camera buzz removed, 8 cuts moved off hits, planned steps, charge is a run not a skate; Kamehameha charge shortened to pay for it; contact 32.00 unchanged. Joint steps >30 deg 110/108 -> 11/17. Old data ServerStorage.Goku263Data_prefluid.

<!-- kit-324j -->
## Upgrade 324j (2026-10-24): VFX and animation
New non-mesh effects and new clips for the whole kit (M1 x4, Kamehameha, Dragon Rush, Solar Flare, Spirit Bomb, Instant Transmission); damage and cooldowns unchanged. Design, beat sheets, layer tables and budgets: [Upgrade 324](Goku/Upgrade%20324.md). Status: installed in Studio (Edit, not saved) 2026-10-24; kill switch `HeroMotion324J` attributes; Play test pending. Ctrl+S, then Publish.
<!-- /kit-324j -->
