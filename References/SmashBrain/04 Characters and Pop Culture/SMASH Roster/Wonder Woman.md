---
title: "Wonder Woman"
tags: [hero, dc]
aliases: [WonderWoman]
---
# Wonder Woman

## Identity
- Franchise: DC
- Internal id: `WonderWoman`
- In-game display name: Wonder Woman
- Role/title text: AMAZON VANGUARD
- Colour: RGB 255, 203, 76
- 2026-10-12: equipment remade in Blender (shield, sword, bracelets): ServerStorage.WW219Assets, Wardrobe133C.
- Duel mode style (DuelCatalog158): Lasso pressure and shield advances alternate with bracelet timing.

## Stats
- Health: 230 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 9

## Movement
- Flight: no flight toggle in the catalog.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Lasso of Truth | Cast the glowing Lasso of Truth at the enemy you're looking at (up to 30 studs). It cinches tight, hauls them in and you meet them with a shield uppercut. | see description | 11 |
| C | Bracelets of Submission | Cross the bracelets: for almost a second, attacks from the front ring off them harmlessly. Then clash them together in a golden concussion wave - a bigger one if anything was deflected. | see description | 13 |
| V | Shield Charge | Charge 16 studs behind your raised shield, taking far less damage from the front and bowling enemies aside, then finish with a rising sword cut. | see description | 15 |
| G | Wrath of the Gods | Raise your sword to the sky and call down golden lightning, then leap and drive the charged blade into the marked circle. | see description | 28 |
| RMB | Amazon Leap | A mighty forward leap of about 18 studs that lands shield-first in a small shockwave. | see description | 7 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Amazon Leap. A mighty forward leap of about 18 studs that lands shield-first in a small shockwave.

## Ultimate
- No cinematic ultimate. The G move is the hero's strongest ability.

## Skins
- No skins found in the Skin modules.

## Status
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133C, Catalog135C, Cues135C, Duel170H07, Motion133C, Motion135C

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## Ultimate cutscene v266 assets (2026-10-16, files only)
- Contract: Blender/WonderWoman266/CONTRACT.md. Set + FX builders in Blender/WonderWoman266/env (battlefield.py, fx.py, tex.py, preview.py, fxpreview.py, verify.py).
- Battlefield frame: origin = courtyard centre, paving y 0, flat/clear x,z +-25; steps x +-22 from z -46 (y .75 each) to the stylobate edge z -62 (y 6); temple centre (0,6,-80), full columns top y 29.5; lasso-slam column base (30,0,-6), top y 24.2, plinth + stump stay, 16 chunks + echinus + abacus topple; cliff edge on +X (x ~108 at z 0), sea y -62.
- FX: Sword origin grip, blade -Z (shape matches the in-game WW219 sword); Shield origin left forearm, face -X; LassoSegment unit length along -Z. Gold 255,203,76, pale-gold cores (no pure white).

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Wonder%20Woman.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v266 "Daughter of Themyscira" set and FX (2026-10-16, files only)
- Contract: Blender/WonderWoman266/CONTRACT.md. Meshes: Blender/WonderWoman266/out/WW266_Battlefield.fbx + WW266_FX.fbx with manifests (as-built coordinates in `_hero`, golden-hour lighting in `_lighting`).
- Battlefield frame: origin = marble courtyard centre (paving y 0, x,z +-25 flat and clear); steps x +-22 from z -46 to -62 (rise 0.75, 8 steps); stylobate top y 6, temple centre (0,6,-80); lasso-slam column base (30,0,-6), top y 24.2, 18 breakable pieces; cliff + sea on +X (sea y -62).
- Equipment in the FX file is ported from the in-game WW219 shield/sword shapes so the cutscene matches gameplay.

## Cutscene v266 "Wrath of the Gods" (2026-10-16)
- 40 s, live (WonderWoman profile WRATH OF THE GODS, damage 32.00; V132 WonderWoman=WonderDirector266). Golden-hour Themyscira battlefield (WonderWoman266Assets Battlefield 164 / FX 65).
- Beats: bracelet deflect, lasso cinch, "Then fight me.", yank -> Amazon Leap shield landing, sword draw -> sword-and-shield combo, bracelet golden wave -> lasso swing smashes a column, slam -> shield charge up the temple steps, rising cut -> sword raised, golden lightning, leap, blade into the marked circle 32.00 -> "I will fight for those who cannot.".
- Known: WW266 textures not uploaded (marble courtyard reads as flat tan in places); contact dome small.

- 2026-10-17 fluidity re-author: one retime map (strikes keep speed, recoveries get the time; intro guard, slam-to-charge setup and sword-raise holds shortened), tremors -> slow sway, flinches without rebound, feet planted on courtyard/steps, one contact correction per hit, foe 175 deg flips -> smooth turns, per-hit camera shake -> 7 pushes, 5 cuts moved off contacts, sword twirl at sheathe removed, lasso whip-back 2.9 -> 1.9 studs/frame. Joint steps >30 deg 147/81 -> 27/19; sliding feet 251/260 -> 68/38; crowded beats 9 -> 0. Remaining: leg pops at frame 368 (WW) and 301 (foe), lasso jump at 574, close combo overlap. Old data ServerStorage.WonderWoman266Data_prefluid.

<!-- motion-atlas-character-research -->
## Current research route — 2026-10-17

[Version-specific combat profile](../Motion%20Atlas/Character%20Combat%20Profiles/Wonder%20Woman%20-%20defensive%20purpose%20and%20weapon%20transitions.md) · [Related production exercise](../../14%20Studio%20Production/Motion%20Atlas/Production%20Bridges/03%20A%20shield%20kick%20with%20a%20real%20chamber%20and%20a%20clear%20return.md) · [Current owner R6 standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)

These are sampled-reference studies and proposals, not a new live-game audit or moveset change. Current G-only control-denial and non-mesh VFX rules take precedence over conflicting historical descriptions above.
<!-- /motion-atlas-character-research -->
