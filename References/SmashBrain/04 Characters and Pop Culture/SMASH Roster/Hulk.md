---
title: "Hulk"
tags: [hero, marvel]
aliases: [Hulk]
---
# Hulk

## Identity
- Franchise: Marvel
- Internal id: `Hulk`
- In-game display name: HULK
- Role/title text: GAMMA JUGGERNAUT
- Colour: RGB 129, 217, 101
- Duel mode style (DuelCatalog158): Gamma strength has honest startup; close crushes punish bad spacing.

## Stats
- Health: 270 (base HP; +100 on 2026-10-11)
- Speed tier: heavy (walk 13, sprint 21, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 13, sprint 21.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Thunderclap | A thunderclap shockwave rolls out 30 studs: 28 damage, a shove and a slow. | 28 | 17 |
| C | Groundbreaker | Split the ground in a 30-stud fault line of erupting rock: 30 damage, pops enemies up and slows them. | 30 | 21 |
| V | Gamma Rage | +32% damage, faster movement and less damage taken; you grow larger for 7 seconds. | see description | 31 |
| G | Meteor Crash | unknown | unknown | 42 |
| RMB | Hulk Bound | unknown | unknown | 15 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Hulk Bound. Behaviour unknown.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- Red Hulk (Legendary, 1250 price): Sculpted crimson muscle, charcoal torn trousers and a dark crew cut. Source: Skin153.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, Duel170H_Hulk, HeroCatalog084, Motion097

Related: [Heroes index](INDEX.md), [Marvel heroes](Marvel.md)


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

[Version-specific research dossier](../Quality%20Expansion/Characters/Hulk.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## 2026-10-16 — Cutscene v268 "Hulk Smash" (40 s), animation delivered (files only)
- Data: `Blender/Hulk268/out/HulkCine268.lua` (generator `Blender/Hulk268/anim/hulk_anim.py`); sets/FX `HK268_Canyon.fbx`, `HK268_FX.fbx`. Damage only at the Meteor Crash contact 32.00.
- Beats: chest punch does nothing -> "Puny." -> backhand (arena, cut 2.60) -> Hulk Bound landing on the lakebed -> haymaker + body hook -> catches the kick, four left/right slams, hammer-spin throw into the tank (crumples, rolls) -> Thunderclap -> Groundbreaker pillars launch the foe onto the east-wall shelf -> Gamma Rage growth 1.0->1.35 + sky roar -> Hulk Bound up the wall, punch off the cliff -> bound to the mesa top -> Meteor Crash from ~300 studs up -> crater, shrink back, "Hulk is strongest there is.", cover 39.5.
- Not yet integrated or tested in Studio; see [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md).

## Cutscene v268 "Meteor Crash" (2026-10-16)
- 40 s, live (Hulk profile METEOR CRASH, damage 32.00; V132 Hulk=HulkDirector268). Dusk desert canyon (Hulk268Assets Canyon 134 / FX 72).
- Beats: punch does nothing, "Puny.", backhand -> Hulk Bound crater landing -> heavy punches, grab-and-slam left/right, tank throw -> Thunderclap shockwave, Groundbreaker fault line + rock pillars -> Gamma Rage grow 1.0->1.35, roar -> wall leap, cliff punch -> mesa leap, meteor fall -> contact 32.00 crater + slabs -> shrinks back, "Hulk is strongest there is.".
- Director normalises the live rig to R6 and scales by the scale track (untested on the real oversized Hulk model - check in a playtest).
- Install fix: gamma aura only at the rage peak and far more transparent (it hid Hulk completely).

- 2026-10-17 fluidity re-author: one retime map (punches/kick catch 1.3x, four slams 1.38x, throw flight, Groundbreaker wind-up, shelf landing->cliff punch and mesa landing->leap slower; slow rise, walk, Gamma Rage, sky rise/fall shortened), slams hold the foe overhead then swing over ~8 frames (held foe max 6.3 -> 4.0 studs/frame), hammer spin on sliding feet replaced by a wind-up + step + heave into the tank, walk to the clap is planted steps, tremors -> slow heave, camera only pushes on big beats + slams (punches/pillars/footsteps no longer shake it), cuts moved off contacts. Joint steps >30 deg 83/42 -> 0/0; crowded beats 5 -> 0. Remaining: 30 small planted-foot slides (worst 0.28) around the throw, foe get-up slides, head overlap after the body hook. Old data ServerStorage.Hulk268Data_prefluid.

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/04%20Hulk%20-%20land%20somewhere%20meaningful.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->

<!-- studio-mastery-session003 -->
Research route (not a moveset change): [Character identity must change the action plan](../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/16%20Character%20identity%20must%20change%20the%20action%20plan.md) proposes distinct performances for the same obstacle. Current dated owner rules and verified live code override historical behavior in this note. No new animation implemented by this research session.
