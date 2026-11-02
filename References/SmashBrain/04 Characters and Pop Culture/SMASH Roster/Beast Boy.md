---
title: "Beast Boy"
tags: [hero, dc]
aliases: [BeastBoy]
---
# Beast Boy

## Identity
- Franchise: DC
- Internal id: `BeastBoy`
- In-game display name: BEAST BOY
- Role/title text: ANIMAL SHAPESHIFTER
- Colour: RGB 102, 227, 103
- Duel mode style (DuelCatalog158): Animal forms alternate pounces, grounded smashes, and diving attacks.

## Stats
- Health: 210 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 8

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Tiger Pounce | Turn into a tiger and spring at the enemy you're looking at (within 18 studs): 8 damage and a stagger on landing, then a mauling for 18 that knocks them down. | 8 | 11 |
| C | Gorilla Smash | Turn into a gorilla, rear up and bring both fists down: 26 damage to everyone within 9 studs, launching them into the air. | 26 | 13 |
| V | Hawk Dive | Turn into a hawk, rise and stoop 26 studs along your aim, raking everyone in the lane for 24 damage and landing behind them. | 24 | 15 |
| G | T-Rex Rampage | Become a T-rex for 3 seconds (40% less damage taken): a roar, three earth-shaking stomps forward (10 each), then bite whoever is in front and toss them (16). | see description | 28 |
| RMB | Hare Bound | Turn into a hare and take one long arcing bound of about 16 studs along your aim. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Hare Bound. Turn into a hare and take one long arcing bound of about 16 studs along your aim.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog135K, Catalog157, Cues135K, Motion135K

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)


## 2026-10-10 — Codex block-avatar design
- Owner explicitly asked Codex to implement the design, not write another Claude prompt. Target: proper blocky Roblox avatars; replace sculpted humanoid shells.
- New Blender models and original face/clothing textures built locally in `RobloxGames/Blender/AvatarReworkCodex`. Six R6 body parts with limb-attached details; neutral and posed renders checked.
- **Not installed or gameplay-tested:** Studio MCP had no connected instances. Existing live appearance has not changed. Preserve current combat, Q/grapple work and locomotion on integration.
- [Design preview](../../91%20Shared%20References/Reference%20Collections/AvatarReworkCodex/design-lineup.png)

![Codex avatar designs](../../91%20Shared%20References/Reference%20Collections/AvatarReworkCodex/design-lineup.png)

## 2026-10-10 — Owner correction: Roblox assets only for avatar rework
Owner explicitly rejected the Blender approach for Doomsday, Hulk, and Beast Boy. Use actual classic Roblox avatar bodies with found Roblox clothing and accessories. The earlier AvatarReworkCodex Blender package is superseded and must not be installed as the approved redesign. Catalog candidate IDs were gathered; appearance, asset loading, and fitting still require verification. Studio MCP currently reports no connected studios, so no live avatar modifications or tests have occurred.

## 2026-10-11 — Roblox asset avatar rework installed
- Installed in Studio Edit, place 123183928199368. Native R6 limbs and torso remain visible; no Blender body replacement.
- `ServerScriptService.BlockAvatarsCodex` consumes sanitized `ServerStorage.BlockAvatarTemplatesCodex`. Scoped hooks in `Costume151` (Hulk/Doomsday) and `Wardrobe157` (BeastBoy). Original scripts backed up under `ServerStorage.UltimateBackups/*_preCodexR6_20261011`.
- Hulk: classic muscle shirt 8902152985, purple torn pants 8902153496, hair 102661184610880, classic Grr face 19398554.
- Doomsday: comic shirt 111657034, JLU pants 76099043657626, fitted bone clusters 107288785248645, classic face; retained small bone details/white crest from the existing costume. Rounded body shell removed from this route.
- Beast Boy: suit 17285136224/17285135927, hair 88880698003563, face accessory 77612913205411. Native body remains visible.
- Runtime tests passed for all three existing costume routes, repeated dressing/no duplicate clothes, visible native limbs, accessory welds/noncollision, Hulk scale round trip, hero switching, and Tiger/Gorilla/Hawk/Trex/Hare restoration.
- Visual fittings inspected in Studio. Review rigs stored in `ServerStorage.AvatarFitReviewCodex`; no review stage left in Workspace. Full combat/skin/menu preview review remains outstanding. No save or publish performed.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Beast%20Boy.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
