---
title: "Darth Vader"
tags: [hero, other]
aliases: [DarthVader]
---
# Darth Vader

## Identity
- Franchise: Star Wars
- Internal id: `DarthVader`
- In-game display name: DARTH VADER
- Role/title text: FORCE JUGGERNAUT (from DuelCatalog158)
- Colour: RGB 255, 69, 62
- Duel mode style (DuelCatalog158): Force control and saber advances favor deliberate midrange pressure.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: vader (walk 12, sprint 18, SpeedPolicy135)
- Base punch (M1) damage: unknown

## Movement
- Flight: no flight toggle in the catalog (legacy hero; unknown).
- Speed: walk 12, sprint 18.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Force Choke | unknown | unknown | 18 |
| C | Saber Throw | unknown | unknown | 12 |
| V | Saber Charge | unknown | unknown | 16 |
| G | Debris Crush | unknown | unknown | 26 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Force Choke | Catch within 20 studs, draw the opponent closer, then strike for 91 total damage. Guard prevents a free approach. | 91 | 9 |
| C | Saber Throw | Fire 2 lane projectiles for 99 total damage. 27-stud reach; jump or guard the approach. | 99 | 8 |
| V | Saber Charge | Advance 14 studs through the lane and strike 3 times for 106 total damage. A miss leaves recovery. | 106 | 9 |
| G | Debris Crush | Mark a 4.5-stud zone within 22 studs; after a visible warning it deals 184 total damage in 1 hit. | 184 | 22 |
| Q | Chosen One | Lift a nearby opponent with one rising strike for 63 total damage; 14-stud reach. | 63 | 8 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
- Name: THE HALLWAY
- Duration: 33.4 s
- Damage: 100 at 32.65 s (impact at 28.2 s)
- Config: UltimateConfig101

**Beats:**
- 0.25-2.4 the arena goes dark; cut to a starship corridor; the door is jammed.
- 5.0-6.6 the crew fall; breathing.
- 7.0 saber ignites; mask at 8.6.
- 9.8-16.0 the barrage: ceiling pin 11.6, slash 12.4, blaster torn away 13.9, push 15.2, run-through 16.0.
- 17.0-17.4 the door cracks; the plans are passed through.
- 18.95-19.3 last crewman shoved aside; door slams.
- 19.8 the choke; throw 23.4; wall hit 24.0.
- 26.2 crushes the data card.
- 28.2 the strike.
- 31.4 saber off; black 32.6; damage 32.65.

**Effects:** Capsule saber core inside three nested glow shells (motion trails off), teardrop blaster bolts, spike bursts, Force rings, scorch marks cooling from orange-white to dark red, a dented console.

**Modules/director:** VaderDirector120 (live director; no 132 version), VaderChoreography120, VaderStage120, VaderFX120 (patched), CinematicActors104, CinematicMath101.

## Skins
- Anakin Skywalker (Legendary, 1200 price): Dark Jedi robes, swept hair, scarred face and a blue lightsaber from before the fall. Source: Skin133.

## Status
- Ultimate: The dent covers the console screen flicker after the wall hit; the glow shells may read as a tube. The G2 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. If the importer adds a SurfaceAppearance, energy meshes may look flat.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CopyCatalog133, Duel170H_DarthVader, Motion097
- Server scripts: DarthVader

Related: [Heroes index](INDEX.md), [Other heroes](Other.md)

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Darth%20Vader.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

## Cutscene v264 "Dark Lord" (2026-10-16)
- 40 s, live (DarthVader profile retimed 40 s, damage 32.00; V132 DarthVader=VaderDirector264, falls back to VaderDirector120). Reactor shaft set (Vader264Assets Reactor 122 / FX 73).
- Beats: Force grip + fling -> walk out of the doorway, ignite -> saber duel + lock -> kick, Force push/pull, backhand -> rips wall panels and hurls them -> saber throw cuts a steam pipe, parry, fist catch -> Force choke lift and throw -> leap, final block, saber strike 32.00 -> collapse, deactivate, turn away.
- Modules Vader264Data, VaderChoreography264, VaderStage264, VaderFX264, VaderDirector264; preview Blender/Vader264/game/preview264.lua.
- Install fix: reactor lighting was pitch black (Brightness 0, very low ambient) - raised ambient/exposure.
- Known: DV264 textures not uploaded (role colours); blade grazes the foe for 1 frame at 33.03; translucent probe/helmet-like set object visible in some shots.

- 2026-10-17 fluidity re-author: recoveries get the time (duel, Force pull->backhand, saber return, choke-throw wind-up), walk-outs re-keyed to fewer heavier steps, panel hurl is one sweep releasing all four, duel footwork = one lead step per strike, landings ease in, tremors and hit wobble removed, 19 per-hit shakes -> 8 pushes, cuts moved off contacts (9 -> 0), S32 lens raised above the rail. Joint steps >30 deg 102/144 -> 3/2; planted-foot slides 6/12 -> 0/1; parry/fist-catch gaps 0.84/0.42 -> 0.30/0.27. Old data ServerStorage.Vader264Data_prefluid.

## Kit upgrade 324x (2026-10-24)
> Owner: "Improve Darth Vader's abilities, make his saber throw better just like in battlefront 2, make his force choke better visually and add some invisible distortion effect, make his G Movie better too."

- **Modules:** `SSS.Vader324x` (server, required by `SSS.DarthVader`), `SpiderCombat.VaderMotion324x` (poses, installed last on RosterMotion), `SpiderCombat.VaderFX324x` (client cues, loaded by FX135Client), `ServerStorage.VaderPreview324x` (Edit preview). Sources: `RobloxGames/StudioBackups324x`.
- **Kill switch:** attribute `Vader324x` on `SpiderCombat.VaderMotion324x` (false = today's kit on the next cast). Backups `DarthVader_pre324x`, `RosterMotion_pre324x`, `FX135Client_pre324x`.
- **C Saber Throw:** wind (.1) and side-arm whip; the saber leaves the hand at .17 s and spins flat (22 rad/s) along a curve to his right, turns at range (14-58 studs) or off a wall, and curves back on the other side to his live hand. 20 on the way out + 20 on the way back per enemy (as before). He can walk and cast X/G while it flies; swing and block wait for the catch (`VaderCatch324x`). No trail: glow sleeves, a faint spin haze, a pulsing light and a "vwom" hum.
- **X Force Choke:** same catch rule; victim lifted 3.4 studs over .45 s, turned to face him, held to 1.72 s; 1 + 4 x 5 = 21 (as before). Vader: Force hand raised, tense tremor, a squeeze on every tick. Victim: hands at the throat, kicking. FX: contracting dark rings at the throat, dark wisps, a dark-red grip line, the "invisible distortion" (near-clear ripple, vortex and haze particles at the throat and along the grip line), dark ripple rings on the ground, and a short grade / blur / FOV squeeze for the victim (lighter for anyone within 45 studs).
- **G Debris Crush:** same hold (2.4 s), damage (8 x 4..9) and knockdown rule (last piece, charge over .55). Pieces tear out of the ground one by one, orbit heavily, are drawn in to his hand (.2 s), then hurled after a lunging Force thrust; cracks, dust, dark ripple pulses every .5 s, camera shake and FOV punch on the release and the last impact.
- **V Saber Charge:** unchanged, plus CombatAssist088's ability assist on its lane hits (CombatTiming324 `AbilityAssist`).
- **Damage per cooldown:** unchanged (X 21/18 s, C 40/12 s, V 32/16 s, G 32-72/26 s; HeroPower323 still scales it). Cooldowns unchanged.
- **Play-test:** C at open ground, at a wall, while walking; X on a bot and on a player (victim view); G short and full hold; V into a strafing bot; flip `Vader324x` off and repeat C/X/G.
