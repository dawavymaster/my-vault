---
title: "Superman"
tags: [hero, dc]
aliases: [Superman]
---
# Superman

## Identity
- Franchise: DC
- Internal id: `Superman`
- In-game display name: SUPERMAN
- Role/title text: KRYPTONIAN POWERHOUSE (from DuelCatalog158)
- Colour: RGB 170, 220, 255
- Duel mode style (DuelCatalog158): Breath control and heat vision open a path to committed Kryptonian hits.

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
| X | Freeze Breath | unknown | unknown | 13 |
| C | Laser Vision | unknown | unknown | 15 |
| V | Kryptonian Rush | unknown | unknown | 18 |
| G | Meteor Slam | unknown | unknown | 28 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Freeze Breath | Commit to a 21-stud sustained lane beam: 4 ticks, 82 total damage. Recovery leaves an opening. | 82 | 9 |
| C | Laser Vision | Commit to a 30-stud sustained lane beam: 5 ticks, 102 total damage. Recovery leaves an opening. | 102 | 8 |
| V | Kryptonian Rush | Advance 17 studs through the lane and strike 3 times for 107 total damage. A miss leaves recovery. | 107 | 9 |
| G | Meteor Slam | Bring the attack down within 12 studs for 185 total damage over 1 impact. The windup gives time to move. | 185 | 22 |
| Q | Aimed Flight | Advance 14 studs through the lane and strike once for 35 total damage. A miss leaves recovery. | 35 | 6 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-16): v256 "LAST SON OF KRYPTON" (remake, 40 s, DC "Beyond the Sky" brief)**: 100 damage at 32.40 s (full-speed downward finishing blow into Metropolis). Source: [CONTRACT.md](../../../Blender/Superman256/CONTRACT.md).
- Beats: catch 0.62, uppercut 2.8, chase up the skyline, aerial body punch 7.55, above-the-clouds flurry 9.38-10.32 + knee/backfist/hammer fist/cloud catch, haymaker 13.8, into orbit 15.7, forearm hold over the Earth 17.45 ("Take a good look."), break free / block, heat vision 20.7-22.0 (hit 21.0), shoulder guide 24.0, re-entry air sheath 25.0-29.75, brake 29.9, plant/chamber, contact 32.4, crater + dust, rise 34.2, hero silhouette up the avenue, "It's over.", cover 39.5.
- Modules: SupermanChoreography256 / SupermanStage256 (metro + sky from Superman256Assets; orbit uses the Flash250Assets.Earth globe scaled to r=1000 and tilted, because SM256_Orbit's split pieces left a black seam) / SupermanFX256 (cape hang/stream/billow, heat-vision eyes + beams, air sheath, impact flashes, pressure rings, cloud burst, speed streaks, crater slabs/rim/dust) / SupermanDirector256 + Superman256Data. Config: appended retime override (40 s / 32.4) before Config.ForHero; client V132.Superman = SupermanDirector256. Backups ServerStorage UltimateConfig101_pre256, UltimateClient101_pre256. Preview checked: sky flurry, orbit + Earth, heat vision, Metropolis impact, final hero shot (lighting fixes: brighter orbit, toned-down Metropolis). QAUlt188 OK.

**Previous (replaced 2026-10-16)**
- Name: LAST SON OF KRYPTON
- Duration: 24.8 s
- Damage: 100 at 23 s (impact at 16.45 s)
- Config: UltimateConfig101

**Beats:**
Authored clock 0-10.8, remapped to 24.8 real seconds:
- 0 descent; 0.95 orbit; 1.3 anticipation.
- 1.65 blitz; 1.77 grab; 2.03 ascent.
- 2.9 aerial strike; 3.4 aerial catch; 3.55 space.
- 4.45 punch; 4.62 re-entry.
- 6.12 ground impact (real 16.45 s).
- 6.45 return flight; 7.1 superhero landing.
- 7.65 heat vision; 9.25 aftermath; 9.55 damage (real 23.0 s); 10.2 recovery.

**Effects:** ShockRing meshes replace the five Beam rings; EntrySheath plasma cone during re-entry; raised-rim Crater, spreading CrackNet, jagged asphalt slabs and rocks; heat vision rebuilt as HeatCore plus a helix HeatSheath growing out of the eyes over 80 ms, with a HeatSplash at contact; WindStreak blades replace smoke wisps. 14 meshes, 16,858 tris.

**Modules/director:** SupermanDirector104, SupermanChoreography104, SupermanFX104, SupermanStage104, SupermanCape104 (the rework replaced FX104 and Stage104).

## Skins
- White Lantern Superman: cosmetic variant. Source: Skin089.
- Recovery Suit (Legendary, 1100 price): The black and silver recovery uniform with Clark's long, swept-back hair. Source: Skin133.

## Status
- Ultimate: None specific. The ForceField-plus-texture look on rings and sheaths may need brightness tuning. The G1 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. Test with and without the asset folder, on Low quality with Reduced Flashes, and with Destroy called mid-sequence. Textures are procedural images made in Python.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogPrime180, CopyCatalog133, Duel170H_Superman
- Server scripts: Superman

## v256 non-mesh VFX rework (2026-10-17, on disk, not installed yet)
- `SupermanFX256` effects are now particles, beams and trails. The cape, crater rim and slabs stay mesh.
- The impact wash is blue-tinted and lasts 0.1 s or less. The impact light range is 30.
- Burst sizes follow the camera distance. The old mesh rings peaked at 25-116 studs inside frames only 6.6-15.9 studs tall.
- Reference receipt: Superman_Injustice_Comparison.mp4 (7.97-8.10, 11.87-11.93, 12.57-12.80, 9.30, 13.43 s), the Man of Steel clip 76GpM2OVbYo (185.2-186.8, 241.4-242.3 s) and DC stills 01/02/03/08. These were sampled frames, not playback.

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## 234 move rework (2026-10-13, owner: improve every move except heat vision, Blender)
- Effects built in Blender (`Blender/Superman234/superman234.py`, `out/SM234_All.fbx`, manifest): FrostCone (spiral ForceField frost shell + ice core + frost ribbons), IceCrust (3 crystal groups + frost disc), FrostSpike, VaporCone, ShockRing, ClapDome, EntrySheath (plasma + flame shells), Crater (rim, floor, glowing cracks, 12 rocks). 31 MeshParts in ServerStorage.SM234Assets.<Effect> (attribute Offset234). Module ServerScriptService.SM234Kit (Build/Scale; role -> material).
- Superman (ModuleScript) patched visuals only (damage, timing, movement unchanged; old visuals stay as fallback): X breath = frost cone from the mouth + ice spikes marching along the ground + ice crust on frozen targets that shatters after 3 s (smoke particles off); V rush = vapour cone riding in front + shock rings peeling off, clap = forward pressure dome + two upright rings + ground ring; G meteor = launch ring, re-entry plasma sheath during the dive, crater with glowing cracks and flying rocks + double impact ring (fire particles and box shards off). ring() now uses the ShockRing mesh. C heat vision untouched. Backup ServerStorage.Superman_pre234; patch blocks in `Blender/Superman234/superman234_patch.lua`.
- Clips (`superman234_anim.py` -> ReplicatedStorage.SpiderCombat.SupermanClips234, installed by SpiderG215Motion): SupermanPunch1-3 (jab, cross, overhead hammer), SupermanBreath, SupermanRush116 (new clip; it had none), SupermanClap (pose now held .7 = clip length), SupermanAscend, SupermanMeteor, SupermanImpact; refs Injustice Super Breath, Flying Punch, Super Clap, Up Up and Away, super re-entry. SupermanLaser untouched. Not yet playtested.
- 2026-10-13 (235, owner): Freeze Breath keeps its OLD breath particles; frost cone + ground spikes removed. The ice crust stays, grows from the target's feet and follows them until it shatters (3 s).


## Research session 8 — 2026-10-15

[Film action and creature spectacle](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Film%20action%20and%20creature%20spectacle.md). Existing session1 nine sampled frames and explicit Superman observations reconciled into roster record; no new viewing counted. Research only; no live edits, additional damage, or new cinematic ultimate authorized. Approved locomotion/UI and G-only stun/knockdown remain authoritative.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Superman.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

- 2026-10-16 fluidity re-author (all targets met on the checker): planned lift-arc-plant steps for both actors, joint limiter 26 deg/frame outside strikes, look-ats/hand pins/camera hand-overs fade instead of switching, 9-17 Hz tremors and per-hit camera buzz removed, flurry is one held shot, hammer fist / cloud burst / haymaker spread 0.73 s and 1.50 s apart, 2-frame hit-stop added at 32.40 (punch faster into contact). Joint steps >30 deg 39/17 -> 0/0, foot slides 9/5 -> 0/0. Old data ServerStorage.Superman256Data_prefluid.
- 2026-10-17 automated compliance audit (read-only, data level): [Superman256 report](../../14%20Studio%20Production/Workflows/Compliance/reports/Superman256.md) lists every [AUTO] rule with worst values and failure times for the fix pass.

<!-- directed-production-20261019 -->
## 2026-10-19 — Character direction study

[New reference study and original scene exercise](../Directed%20Production/Character%20Direction/03%20Superman%20-%20flight%20separation%20and%20ethical%20framing.md). Sampled visual evidence and production proposals only; no moveset, roster or live-animation change.
<!-- /directed-production-20261019 -->
