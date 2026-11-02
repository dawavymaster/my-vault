---
title: "Kratos: Upgrade 324aa (moveset)"
tags: [hero, kratos, upgrade-324, moveset, animation, vfx]
date: 2026-10-24
status: authored offline; Studio install pending (see "Studio" below)
---
# Kratos: Upgrade 324aa (moveset)

> Owner: "Improve Kratos's movesets make them more applicable and roper animation, and make them fit into Smash Universe and usable. Improve the cutscene in the same way. Make it better."

Related: [Kratos](../Kratos.md) · [Ultimate 324aa](Ultimate%20324aa.md) · [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) · [VFX pipeline](../../../03%20VFX/SMASH%20Production/VFX%20pipeline.md) · [R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · precedent: [Darth Vader 324x](../Darth%20Vader.md), [Rick Grimes 324](../Rick%20Grimes/Upgrade%20324.md)

## Where his kit lives

| Piece | Source |
|---|---|
| X / C / V / G handlers | `SSS.Kratos` (legacy hero script: `K.Cast(c, action, a)`, actions Arachnid / Tornado / Pull / Aerial). Cooldowns `13 / 17 / 21 / 30` (x1.38 live, CooldownScale214). |
| M1 | `K.Punch`, the 4-swing string from `CombatTiming324` (`KratosAxe1-4`, windups .24 / .24 / .24 / .28). Animation: `Anim323` blade slashes + `KratosAxe4` (Greatsword 5 with the axe grip). **Kept.** |
| Q | Plain dash; `Anim323` 324l gives him the shoulder-charge forward dash. **Kept.** |
| Names | `CopyCatalog133` (`Axe Throw / Blades of Chaos / Spartan Rage / Skyfall Execution`). |
| Poses | `RosterMotion` banks + `BlenderClips177.Kratos` (abilities), `KratosPoseTrack` (old chain offsets), `SPS.KratosVisuals` (old chain renderer). |

**Problems found in today's kit:**
- X: the axe flew out and straight back; no decision, no setup.
- C: three identical 12-damage cones built from server-side Parts moved every Heartbeat (heavy on the network), no extender role.
- V "Spartan Rage" was a leap slam that writes `KnockdownUntil` (only G may knock down; KnockdownGuard206 cancels it).
- G "Skyfall": launch, axe throw, slam; fine role, weak readability.
- Nothing answered a rushdown: no guard, parry or counter.

## The 324aa kit (roles)

| Key | Name | Role | What it does |
|---|---|---|---|
| M1 | Leviathan Axe string | pressure | unchanged (CombatTiming324, Anim323 slashes, KratosAxe4 finisher) |
| X | **Leviathan Throw / Recall** | ranged + setup | Throw (release .20): the axe flies 110 st/s up to 60 studs and **lodges** in the first enemy (**20**, frost slow 1.2 s x0.6) or wall / floor. Press **X again** (open .6 s after the throw) or wait 3 s: it **flies back** on a curve, **14** to everyone it passes; an enemy it was lodged in is **ripped toward Kratos** (0.28 s pull to 4 studs in front = M1 range). The cooldown starts on the recall. While the axe is out he can still use C, V and G (God of War's weapon swap). |
| C | **Blades of Chaos** | mid range + extender | Lash 1 right-to-left (**11**, 12 studs, 160°), lash 2 left-to-right (**11**), the **Chaos Lash** two-blade overhead whip (**16**, 14 studs, 50°) that **drags** the victim to his feet and burns (slow .8 s x.75). |
| V | **Guardian Shield** | counter + gap close | The shield snaps open. A hit taken in **.06-.50** is **parried**: the attacker gets the game's parry stun (.35, stamped like every parry) and a **shield bash (34)**. No hit: a **13-stud shield rush**, **24** to the first enemy met (shove + .6 s slow). |
| G | **Spartan Rage** | payoff, the ONLY knockdown | Grab within 10 (crosshair or assist). Roar (others shoved, no damage), three fists **6 / 6 / 6**, a rising uppercut **10** that launches, the Leviathan **flies to his hand** (from wherever it lies), he bounds up after the victim and slams them into the ground: **26 + knockdown**, frost wave **10** to others in 12. |
| Q | shoulder-charge dash | mobility | unchanged (owner rule: Q is a movement dash, no damage) |

**Combo routes:** X lodge -> recall rip -> M1 string; M1 string -> C (Chaos Lash drags back into M1 range); V rush -> M1; any -> G. A rushdown is answered by V.

**Close range uses the ability assist:** C's three lashes, V's rush target and contact, and G's grab pick targets from the old sphere **plus** `CombatAssist088.AssistAll` while `CombatTiming324`'s `AbilityAssist` is on (the Vader 324x pattern; pcall-guarded).

**Owner rules kept:** only G knocks down; X/C/V use slows, a .3 s pull, shoves and the standard parry stun; no gore; non-mesh VFX; cooldowns unchanged.

## Damage budget (raw; HeroPower323 and the ability x0.9 apply on top, unchanged)

Metric: damage per cast / base cooldown, single target, summed over X/C/V/G (the HeroPower323 normalisation is untouched).

| Move | Today dmg | Today dmg/cd | 324aa dmg | 324aa dmg/cd |
|---|---|---|---|---|
| X (cd 13) | 19 out + 19 back = 38 | 2.923 | 20 lodge + 14 rip = 34 | 2.615 |
| C (cd 17) | 3 x 12 = 36 | 2.118 | 11 + 11 + 16 = 38 | 2.235 |
| V (cd 21) | 36 (leap slam) | 1.714 | counter 34 / rush 24 (avg 29) | 1.619 / 1.143 (1.381) |
| G (cd 30) | 10 + 16 + 22 = 48 (+10 splash) | 1.600 | 6 x 3 + 10 + 26 = 54 (+10 splash) | 1.800 |
| **Sum** | | **8.355** | | **8.27 (counter, -1.0 %) / 7.79 (rush, -6.7 %) / 8.03 (average, -3.9 %)** |

Today's V hit everyone in 17 studs; the new V is single-target but a read (counter) or a gap close (rush). G gains 6 for a longer, committed animation (2.1 s, no escape).

## Animation (Pending324/kratos324aa/kit, Blender headless, kitcore324 baker)

`kratos_kit.py` -> `RS.SpiderCombat.KratosClips324aa` (30 fps HRP-space rows, the Kit324Clips / GojoClips315 format). Home stance: a Spartan's guard (wide, planted, small drop, shield shoulder forward, axe low in the right hand). Clips play on absolute time = the server beats (`KratosMotion324aa`, installed last on RosterMotion). While he walks through Throw / Recall / Catch / Blades / Shield, the legs and hip height come from the gait (no skating). The axe uses Anim323's grip frame (handle out of the fist, edge down).

| Clip | Length | Beats | Max joint step (30 fps) | Sole drift |
|---|---|---|---|---|
| `Kratos324_Throw` | .55 | coil .11-.13, release .20 (snap 4 frames) | 73.8 (the whip) | .010 |
| `Kratos324_Recall` | .30 (held) | open hand .12 | 27.7 | .001 |
| `Kratos324_Catch` | .42 | slap .03, absorb .16 | 23.4 | .001 |
| `Kratos324_Blades1` / `2` | .42 each | wind .12, lash .20 | 91.8 / 90.4 (the sweep) | .003 / .008 |
| `Kratos324_Blades3` | .62 | blades high .14-.22, whip .28, yank .40 | 59.0 | .008 |
| `Kratos324_Shield` | .55 | shield open .06 | 36.1 | .008 |
| `Kratos324_ShieldBash` | .48 | recoil .07, bash .14 | 33.8 | .008 |
| `Kratos324_ShieldRush` | .50 | low bound .04-.29, bash .20, land .32 | 34.2 | .022 |
| `Kratos324_Rage` | 2.10 | roar .2, fists .42 / .58 / .74, uppercut .98, axe in 1.18, bound 1.25, slam 1.72, tucked landing crouch | 75.6 | .052 |

Strikes are 4-8 frames; the large per-frame numbers are the strike whips themselves. Review sheets (three views, target dummy): `Pending324/kratos324aa/review/kit/*_sheet.png`.

## VFX (`RS.SpiderCombat.KratosFX324aa`, loaded by FX135Client; non-mesh)

- X: the flying axe is a **copy of his own costume axe** spinning about its head, with frost mist and glints; lodge frost burst (+ ring on walls), rip burst, catch burst; sounds heavySwing / swordStab / ice / rip / clang.
- C: part-built blades on chains (prop), fire flipbook + embers on each blade, a fire Trail while thrown, chains sag when slack; lash hits = ember / fire bursts.
- V: part-built Guardian Shield on the left forearm (unfolds in .07 s), parry ring + sparks + light, rush dust and streaks, bash impact.
- G: rage fire + embers on the torso, eye glow, roar ring + dust + shake, fist impacts, the axe's flight to his hand, frost slam (ring, shards, cold mist, flare).
- Lights <= 3 brightness, everything gone within ~1.5 s, `F.low()` halves counts.

## Kill switch

Attribute `Kratos324aa` on `ReplicatedStorage.SpiderCombat.KratosMotion324aa` (`false` = today's kit at the next cast; the old poses, server code and KratosVisuals chains return; the client FX ignore new cues). The same switch also turns the 324aa cutscene off (see Ultimate 324aa).

## Studio

(filled in after the install)

## Owner play-test checklist

1. **X:** throw at a bot. Expect the axe to stick in it with a frost burst and the bot slowed. Press X: the axe flies back on a curve and drags the bot to your feet; follow with M1. Throw at a wall and recall: anyone on the return line is hit.
2. **X timing:** throw and do nothing: it returns by itself after 3 s and the cooldown starts then.
3. **C:** two burning lashes then the overhead whip; a bot 12 studs away is dragged back to you.
4. **V (counter):** stand in front of a punching bot and press V just before its hit: gold flash, the bot is stunned, shield bash.
5. **V (rush):** press V with nobody attacking: a 13-stud shield charge into the nearest bot in front.
6. **G:** next to a bot: roar, three fists, uppercut, the axe flies to your hand, bound and slam; the bot is knocked down and others nearby take the frost wave.
7. **G with the axe out:** throw X, then G: the axe flies back from where it stuck during the rage.
8. **Kill switch:** set `KratosMotion324aa` attribute `Kratos324aa` = false: the old kit returns on the next cast.
9. Afterwards press **Ctrl+S**, then **Publish**.
