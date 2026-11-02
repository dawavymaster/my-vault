---
title: "Atrocitus"
tags: [hero, dc]
aliases: [Atrocitus]
---
# Atrocitus

## Identity
- Franchise: DC
- Internal id: `Atrocitus`
- In-game display name: ATROCITUS
- Role/title text: RED LANTERN OF RAGE
- Colour: RGB 255, 42, 36
- Duel mode style (DuelCatalog158): Rage burns the lane; close vortex and chain-drain force scrambles.

## Stats
- Health: 240 (base HP; +100 on 2026-10-11)
- Speed tier: standard (walk 16, sprint 26, SpeedPolicy135)
- Base punch (M1) damage: 11

## Movement
- Flight: yes, toggled with the special key. Flight speed 28, flight sprint 38; flight meter 3.2 s, refills on the ground.
- Speed: walk 16, sprint 26.

## Moves
| Key | Move | Description | Damage | Cooldown (s) |
|---|---|---|---|---|
| X | Napalm Vomit | Spew a torrent of blood-red napalm along your aim. It clings and burns: anyone caught keeps burning, and the ground it lands on stays on fire. | see description | 12 |
| C | Blood-Nado | Become a towering tornado of boiling blood and rage for 1.8 seconds - steer it with your camera. Anyone it touches is sucked into the funnel and battered, then the vortex bursts and flings them away. | see description | 14 |
| V | Life Drain | Rip the blood out of an enemy you can see. It streams into your ring, draining their health into yours. | see description | 16 |
| G | The Butcher | Impale the closest enemy on a rage blade, smash them into a wall of rage, and loose the Butcher - the living Rage entity - to trample them. Then bathe them in napalm. | see description | 30 |
| RMB | Rage Charge | Barrel forward wrapped in rage plasma. Whoever you run into is pinned and pummelled, then knocked flat by a haymaker. | see description | 8 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

## Special
- Special key: RMB. Move: Rage Charge. Barrel forward wrapped in rage plasma. Whoever you run into is pinned and pummelled, then knocked flat by a haymaker.

## Ultimate
- Name: THE HEART OF RAGE
- Duration: 30 s
- Damage: 100 at 24 s (impact at 24 s)
- Config: UltimateConfig101

**Beats:**
- 2.0 jaw hit; 2.95 line.
- 4.15 catch; 4.85 body punch; 5.95 chain.
- 8.0 haul through the cracks; 10.2 swap to Ysmault.
- 13.0 parry; 14.15 plasma.
- 17.2 roar; 18.0 giant construct.
- 24.0 crush and damage.
- 26.0 advance; 29.0 strongest frame; 30.0 end.

**Effects:** AtrocitusFX188 (keeps the angle fallback fix): PlasmaBurst, CrackSeg, MagmaDisc, PlasmaPour.

**Modules/director:** AtrocitusDirector188, AtrocitusChoreography188, AtrocitusFX188, AtrocitusSet188, AtrocitusSound188, CineSet132.

## Skins
- No skins found in the Skin modules.

## Status
- 2026-10-10 fix: the Ysmault set crashed while building (AtrocitusSet188 line 276, `table.insert(t, select(1, kit:Light(...)))` passed 3 args), so the scene never left the arena. Wrapped in parentheses; QAUlt188 now runs clean with the set. Backup AtrocitusSet188_pre192.
- Ultimate: No blockers. One-frame torso snaps at 1.38 and 20.8 and an arm snap at 13.0; small body overlaps; sun-solve cost at set start; plasma passes through the victim's body at 14.15-14.75; the giant fists rise through the floor; the real effects have never been seen running. The G5 install notes say nothing has been run in Roblox Studio yet. G5 only replaces the FX module with Blender meshes (each under 10k tris, one 512x512 atlas); directors, timing, damage and camera are unchanged, and every mesh falls back to the original part if its asset is missing.
- Other known issues: none recorded in the sources.
- Defined or referenced in: Catalog133B, Catalog135B, Cues135B, Duel170H04, Motion133B, Motion135B

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)
- 2026-10-11: ultimate animation smoothed in the Choreography188 module (twitch fix, see Timeline).

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Atrocitus.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->
