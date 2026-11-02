---
title: "Doomsday"
tags: [hero, dc]
aliases: [Doomsday]
---
# Doomsday

## Identity
- Franchise: DC
- Internal id: `Doomsday`
- In-game display name: Doomsday
- Role/title text: KRYPTONIAN EXTINCTION
- Colour: RGB 184, 207, 159
- Duel mode style (DuelCatalog158): Bone-covered bulk; eruption reach balances slow startup.

## Stats
- Health: 245 (base HP; +100 on 2026-10-11)
- Speed tier: heavy (walk 13, sprint 21, SpeedPolicy135)
- Base punch (M1) damage: 10

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 13, sprint 21.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Bone Eruption | Punch the ground: jagged bone spikes erupt in a line 24 studs down your aim, impaling and launching everyone along it. | see description | 11 |
| C | Extinction Stomp | Rear up and stamp. The quake cracks the ground for 10 studs around you, throws rocks and knocks everyone down. | see description | 14 |
| V | Adaptation | Roar as your body adapts: fresh bone spikes split out of your arms and back. For 5 seconds you take 35% less damage and hit 15% harder. The roar shoves close enemies back. | see description | 16 |
| G | Doomsday Leap | Hold to aim. Leap high into the sky and come down on the marked circle like a meteor: a crater, shockwaves and a wall of dust. | see description | 28 |
| RMB | Juggernaut Charge | Lower your head and plough 16 studs forward, tearing up the ground. Everyone in your path is battered aside. | see description | 9 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Juggernaut Charge. Lower your head and plough 16 studs forward, tearing up the ground. Everyone in your path is battered aside.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog134B, Catalog135F, Cues135F, Duel170H12, Motion134B, Motion135F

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

[Version-specific research dossier](../Quality%20Expansion/Characters/Doomsday.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
