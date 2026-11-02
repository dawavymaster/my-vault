---
title: "Deathstroke"
tags: [hero, dc]
aliases: [Deathstroke]
---
# Deathstroke

## Identity
- Franchise: DC
- Internal id: `Deathstroke`
- In-game display name: DEATHSTROKE
- Role/title text: ARMED TACTICIAN (from DuelCatalog158)
- Colour: RGB 243, 151, 76
- Duel mode style (DuelCatalog158): Pistol spacing switches briefly into focused sword pressure.

## Stats
- Health: 200 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Twin Swords | unknown | unknown | 12 |
| C | Stun Grenade | unknown | unknown | 16 |
| V | Sniper Switch | unknown | unknown | 5 |
| G | Execution | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Sword Combo | Strike within 7 studs 3 times for 104 total damage. Spacing outside the reach punishes the commitment. | 104 | 8 |
| C | Stun Grenade | Fire one lane projectile for 68 total damage. 24-stud reach; jump or guard the approach. | 68 | 9 |
| V | Switch Weapon | Enter a focused stance for 4 seconds: +13% damage and +7% speed. Recasting never stacks it. | 0 | 11 |
| G | Sword Finisher | Advance 15 studs through the lane and strike 5 times for 180 total damage. A miss leaves recovery. | 180 | 21 |
| Q | Tactical Reposition | Move 11 studs along the lane, then recover. This movement grants no damage immunity. | 0 | 5 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-16): v259 "CONTRACT COMPLETE" (new, 40 s)**: 100 damage at 33.00 s (full-speed execution strike). Source: [CONTRACT.md](../../../Blender/Deathstroke259/CONTRACT.md).
- Beats: orange lens flare 2.3, cut to the rainy harbour 2.6; kneeling sniper on the crane boom, scope glint 3.85, tactical vision 4.1-5.2 (bullet path), shot 5.2; rappel 5.88, three-point landing 6.7 ("You should have run."); twin katanas 8.48-14.35 (13 cuts, parries 9.85/12.62, sword thrown 11.15 and caught 11.78); gun-kata 15.68-19.95 (10 shots, pistol whip, knee, kick into a container, dent 18.95); staff 20.25-23.45 (launch over the SE container); roof vault, grenades 25.1/25.45, explosions 26.05/26.35, walk out of the smoke 26.95; redraw 28.45, dash 30.0, last parry 32.4, execution 33.0; flick, sheathe 35.45, "Contract complete.", cover 39.5.
- Modules: DeathChoreography259 / DeathStage259 (night harbour from Deathstroke259Assets.Harbor) / DeathFX259 (props in hand with the animation's grips, sheaths, rappel cable, thrown sword, grenades, scope glint, bullet path, muzzle flashes + tracers, sword trails + slash glows, dent sparks, explosions, rain, lens flare) / DeathDirector259 + Death259Data. Config retime 40/33; client V132.Deathstroke = DeathDirector259. Backups *_pre259. QAUlt188 OK. NOT visually previewed yet (Studio viewport frozen / text-input panel in front).

**Previous (replaced 2026-10-16): v138**
- Name: CONTRACT COMPLETE
- Duration: 31 s
- Damage: 100 at 18.78 s (impact at 18.78 s)
- Config: UltimateConfig101

**Beats:**
- 0.00 push into his orange lens until it flares white.
- 1.25 Gotham harbor in the rain, crane shot over the containers; 3.45 standoff.
- 5.25 dodge; 5.72 counter and draw; 6.22 gunshot.
- 6.86 tactical vision, the world slows; 7.72 the bullet ricochets into the enemy's shoulder.
- 8.82 vanishes; 9.30 first strike; 10.42 combo; 12.20 mid-air exchange.
- 13.95 grenade; 14.95 explosion; 15.70 walks out of the smoke; 17.05 final dash.
- 17.52 finishing strike, impact frame and damage 18.78.
- 18.95 sheathes the sword, "Contract complete."; 29.50 back to the arena.

**Effects:** Curved katana, star-petal muzzle flashes, tapered tracers, curved sword-trail sheets, 4-fin slash glow, shrapnel and glowing slivers, textured fireballs. 12 objects, 13,430 tris.

**Modules/director:** DeathstrokeDirector138, DeathstrokeChoreography138, DeathstrokeFX138, DeathstrokeSet138, CineRig122, CinematicMath101.

## Skins
- No skins found in the Skin modules.

## Status
- Ultimate: Selene: 0 errors, 6 warnings. The G4 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. First-playtest checks: mesh orientation (assumes -Z forward, Y up), a texture on an opaque MeshPart overrides its Color, ForceField brightness may need tuning, and a client without the asset folder plays the original effects.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Motion097, Motion135A

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## 236 sniper + animation rework (2026-10-13, owner)
- Kit (from ServerScriptService.SpiderCombat Combat.Deathstroke): M1 pistol (8 rounds), V switches to the sniper (M1 = 24 dmg Pierce shot, 3.5 s, RMB scope), X twin swords 3 cuts, C stun grenade, G execution (dash, cross, spin, rising, leap stab).
- Blender (`Blender/Deathstroke236/ds236.py`, `out/DS236_All.fbx`): new sniper rifle (34 pieces: fluted barrel, muzzle brake, octagonal handguard with orange stripes, folded bipod, receiver, bolt, magazine, grip, scope with lens rings and turrets, skeleton stock, orange butt pad; muzzle at the old marker point) + shot FX (Tracer spindle, 4-petal MuzzleFlash, MuzzleRing, brass Casing, Spark starburst, scope Glint). 44 MeshParts in ServerStorage.DS236Assets (attribute Offset236).
- SpiderCombat patched (backup ServerStorage.SpiderCombat_pre236): rifle welded on equip (old sniper parts removed, SniperMuzzle kept as marker); scope glint visible to everyone while scoped; sniper shot = muzzle flash + expanding ring + tapered tracer + heat streak + spark burst (bigger on a hit) + ejected casing; falls back to the old line/pulse without assets.
- Clips (`ds236_anim.py` -> ReplicatedStorage.SpiderCombat.DS236Clips, installed by SpiderG215Motion): DS236Shot, DS236Reload, DS236SniperShot, DS236SniperReload, DS236Switch, DS236Cut1-3, DS236Grenade, DS236Dash, DS236CrossCut, DS236SpinCut, DS236RisingCut, DS236LeapStab. New names so StrikeMotion116/BlenderClips177 cannot shadow them; server poses and Guns135 (pistol poses) now use them. Not yet playtested.
- 2026-10-13 (242): X is now a spinning katana twirl (see Timeline).

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Deathstroke.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author: one retime map (recovery after each hit gets the time, stroke speed unchanged; sniper hit + rappel 1.35x; lens push, walks, vision, grenade wait compressed); hits on whole frames; 26 deg/frame limiter; legs swing out instead of popping; 7 Hz flinch -> single flinch; per-hit camera shake -> one push on big beats; cuts moved off contacts (7 -> 0 hits near cuts). Joint steps >30 deg 156/88 -> 18/13; katana combo gaps 0.15 -> 0.30 s. Remaining: some dash-step leg pops, deep crouches dig into the dock up to 0.6. Old data ServerStorage.Death259Data_prefluid.
