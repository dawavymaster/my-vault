---
title: "Green Lantern"
tags: [hero, dc]
aliases: [GreenLantern]
---
# Green Lantern

## Identity
- Franchise: DC
- Internal id: `GreenLantern`
- In-game display name: GREEN LANTERN
- Role/title text: RING CONSTRUCT CONTROLLER (from DuelCatalog158)
- Colour: RGB 99, 255, 165
- Duel mode style (DuelCatalog158): Hard-light rockets, warned meteor zones, and a timed construct wall.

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
| X | Rocket Missile | unknown | unknown | 12 |
| C | Construct Hammer | unknown | unknown | 14 |
| V | Meteor Shower | unknown | unknown | 22 |
| G | Construct Convoy | unknown | unknown | 26 |

Keys: X, C, V and G are the four abilities; the special move is on the special key. M1 is a four-hit punch combo.

Duel mode kit (DuelCatalog158, 2D duel mode; damage is on the duel health scale, not the arena scale):

| Key | Move | Description | Duel damage | Duel cooldown (s) |
|---|---|---|---|---|
| X | Rocket Missile | Fire one lane projectile for 94 total damage. 29-stud reach; jump or guard the approach. | 94 | 7 |
| C | Construct Hammer | Bring the attack down within 10 studs for 105 total damage over 1 impact. The windup gives time to move. | 105 | 8 |
| V | Meteor Shower | Mark a 5-stud zone within 22 studs; after a visible warning it deals 98 total damage in 5 hits. | 98 | 10 |
| G | Construct Convoy | Call 3 short-lived strikes within 28 studs for 181 total damage. Each arrives on a fixed, readable beat. | 181 | 21 |
| Q | Brick Barricade | Read an incoming hit during a 0.55-second window and answer for 83 damage. Waiting it out punishes the recovery. Answers close and ranged attacks. | 83 | 11 |

## Special
- Special key move: unknown (legacy hero, not in the shared catalog).

## Ultimate
**Current (2026-10-16): v253 "WILL OF THE CORPS" (rebuilt after owner review)**: 34 s, 100 damage at 27.40 s (titan punch). Source: [CONTRACT.md](../../../Blender/Lantern253/CONTRACT.md).
- Beats: shield block 1.3, giant fist uppercut 2.1, forearm gatling 2.95-4.0, sledgehammer slam 4.9, giant hand grab 5.7 + portal 5.9-6.66, deck crash 7.4, Corps glove 8.7 / artillery 9.9 / chains 10.8-11.4, Mogo ignites 12.8 and fires an orbital beam 14.0 (hit 14.25), battery assembles 15.6-18.6, Corps ring beams 18.8-21.0, battery into GL's ring 21.5, (revision B, owner 2026-10-16) a giant construct DRAGON pours out of GL's ring 22.4, coils the battery, swoops the deck, rears up behind GL and breathes on the foe (breath 27.0, contact 27.4, full speed), dissolves 28.6-28.8; Corps fly smooth eased arcs to their finale marks 28.4-30.0, lantern prison 28.8-30.0, Corps beams form a giant GL emblem in the sky 30.4-31.4, cover 33.5.
- Subtitles: "You picked the wrong fight." / "Mogo. Lend me your strength." / "In brightest day, in blackest night." / "Let those who worship evil's might beware my power." / "Green Lantern's light!" / "Sector secure. Stand down."
- Modules: LanternChoreography253 / LanternStage253 / LanternFX253 (generic construct assembly by part Order) / LanternDirector253 (hides small map props between lens and fighters, restores after); dragon = head track + 40 x2-scale segments laid along the head's travelled path by arc length (Lantern253Assets.Dragon, translucent Neon). VFX layer Lantern253Assets.VFX: lock flares, dissolve motes, impact bursts/shockwaves/arcs/ground cracks, muzzle flashes, beam + breath ripples, breath ring + Lantern253Data (18 children). Meshes: Lantern253Assets.Constructs (12 groups) + FX; platform/battery/Mogo reused from Lantern251Assets. Config Heroes.GreenLantern 34 s; client -> LanternDirector253. Backups ServerStorage UltimateConfig101_pre253, UltimateClient101_pre253.

**Previous (replaced 2026-10-16): v251** (30 s, cannon finale; owner: good quality, boring scene): 30 s, 100 damage at 24.40 s (splash 45, radius 17). Original, not built off Flash v250 (owner rule). Source: [CONTRACT.md](../../../Blender/Lantern251/CONTRACT.md).
- Modules: SpiderCombat LanternChoreography251 / LanternStage251 / LanternFX251 / LanternDirector251 + Lantern251Data (12 child tracks); meshes in Lantern251Assets (Platform, Battery, Mogo, Constructs, FX). Config: `UltimateConfig101.Heroes.GreenLantern`; client uses LanternDirector251. Backups: ServerStorage UltimateConfig101_pre251, UltimateClient101_pre251.
- Beats: 1.3 shield blocks the punch on the live map, "You picked the wrong fight."; 2.3 restraint; 3.6-5.6 portal to the orbital platform; 7.5-8.4 three Corps arrive; 9.4-11.6 battery construct assembles; 13.2 "Mogo. Lend me your strength.", 13.6 pulse from Mogo to the battery; 16.4-19.2 arm cannon assembles, 18 backstop rises behind the pinned foe; 20.35 "This is the power of will."; 24.15 beam, 24.4 contact, backstop breaks; 26.6 constructs disassemble; 27.05 "Sector secure. Stand down."; 29.6 cover back to the map.
- Fixes during the preview pass (2026-10-16): the platform was lit like night, so the lighting changed to a daylight key with green ambient. MeshParts cap at 2048 studs, so Mogo is now r=950 at (500,250,-2600) instead of r=1800 below the horizon. The camera kept going inside the 16-stud cannon, so the director now pushes the lens 11 studs off the barrel axis (minimum height 3).

**Previous (replaced): MOGO'S JUDGMENT** (LanternDirector110)
- Name: MOGO'S JUDGMENT
- Duration: 38.5 s
- Damage: 100 at 37.78 s
- Config: UltimateConfig101

**Beats:**
- 0 night: the opponent walks the causeway; comet dive.
- 4.6 superhero landing with shock rings; 6.1-8.5 rises into a hover.
- 8.9 oath begins ("In brightest day").
- 13.05 the opponent charges; 13.95 construct chains bind them; 15.3 lifted.
- 17.45 ring fired into the sky; 20.45-23.1 planet Mogo revealed.
- 23.35 "Beware my power", slam into the sand; 24.05 charge; 26.62 "GREEN LANTERN'S LIGHT!".
- 30.0 silence; 30.7 impact (beam and crater); 32.6 shockwave; 34.4 aftermath.
- 36.95 return cover; 37.78 damage.

**Effects:** Flame-sheath Comet for the dive, two ShockRing meshes, Crater with cracks and crack glow, rocks, 244 ChainLink construct links with cuff and anchor, SummonSheath triple helix and SummonBurst emblem. 13 meshes, 17,838 tris.

**Modules/director:** LanternDirector110, LanternChoreography110, LanternFX110, MogoStage101, MogoFX101 (only LanternFX110 was replaced; MogoFX101 is shared and untouched).

## Skins
- Yellow Lantern: cosmetic variant. Source: Skin089.
- White Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Red Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Black Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Blue Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Indigo Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Violet Lantern: cosmetic variant. Lantern Corps suit. Source: Skin089.
- Orange Lantern: cosmetic variant. Source: Skin089.

## Status
- Ultimate: The 244 chain links are now MeshParts, so frame time around 23.4-30.7 s needs checking. The G1 install notes (undated) say none of the October 2026 rework has been run in Roblox Studio yet. Test with and without the asset folder, on Low quality with Reduced Flashes, and with Destroy called mid-sequence. Textures are procedural images made in Python.
- Legacy hero: kit comes from CopyCatalog133 and its own server script, not from HeroCatalog084, so descriptions, role text and per-move damage are unknown here.
- Other known issues: none recorded in the sources.
- Defined or referenced in: CatalogTuning097, CopyCatalog133
- Server scripts: GreenLantern, GreenLanternVisual103

## Head kit 326 (2026-10-25, owner: improve hair; white eyes IN the mask, under it, not over it)
- Hair: real catalog hair BrownCharmerHair (376548738). Never model hair.
- Mask and lenses: Blender `Blender/GL326Head/build_v5_cylinder.py`, wrapped on the measured R6 head (a vertical cylinder about 1.19 studs across, front at z -0.60). The opaque white lenses sit 0.023 behind the mask front, inside the openings, and cover the face-decal eyes.
- Stored in ServerStorage.RosterVisualTemplates.GL326Head and welded by RosterWardrobe using the HeadOffset attribute. Both offsets need `*CFrame.Angles(0,math.pi,0)` because the FBX imports mirrored front-to-back.
- Checked in Edit from the front, both 3/4 sides and the side. Not Play-tested yet.

## Look: green aura instead of an outline (2026-10-17, owner)
- Removed the green Highlight outline that `RosterWardrobe` added to the hero.
- Added a green energy aura made of non-mesh particles:
  - `LanternAuraWisp` emitters hug the torso, head and limbs (smoke texture, green, rising softly, locked to the body).
  - `LanternAuraMotes` sparkles rise from the torso.
  - A soft green `LanternAuraLight` sits on the torso (brightness .6, range 7).
- Corps skins (`LanternCorpsSuit115`) recolour the aura to the corps glow colour.
- Backups: `ServerStorage.RosterWardrobe_preAura` and `LanternCorpsSuit115_preAura`.
- Unverified: how the aura looks in play mode (particles don't simulate in edit captures). It may need its strength tuned.

Related: [Heroes index](INDEX.md), [DC heroes](DC.md)

## 230 rework (2026-10-13, owner: better moves, models, energy aura, piece-by-piece disintegration)
- Constructs rebuilt in Blender (`Blender/Lantern230/lantern230.py`, FBX per construct in `out/`, manifest.json): Rocket (ogive nose, 3 hull sections, energy bands, swept fins, canards, nozzle bell, halo ring; 22 pieces), Hammer (octagonal striking faces with rims, centre block with Lantern emblems both sides, segmented shaft, grip wraps, collar, pommel; 21), Meteor (core + 9 rock plates + teardrop tail + streaks; 14), Car (25) and Truck (44, framed cargo segments, emblem). Every construct is many pieces so dissolve() still scatters them piece by piece.
- Energy aura: two Blender shells per construct, AuraIn (tight, Neon, pulsing) and AuraOut (noise-displaced flame shell, ForceField material so it shimmers). Aura fades first when a construct dissolves.
- Clips (`Blender/Lantern230/lantern230_anim.py` -> `out/LanternClips230.lua`): LanternCast, LanternHammer, LanternMeteors, LanternWall, LanternConvoy, same durations and contact beats as the server (references: Injustice GL Lantern's Might, construct mace slam, super opening, Brick Wall, Injustice 2 Jet/Train summons).
- Roblox module `Blender/Lantern230/GL230Constructs.lua` (Build(name) from ServerStorage.GL230Assets, falls back to the old part constructs).
- Installed 2026-10-13: 136 MeshParts in ServerStorage.GL230Assets.<Rocket|Hammer|Meteor|Car|Truck> (manifest size/offset, attribute Offset230, importer yaw fixed per mesh). ServerScriptService.GL230Constructs (Build/Pulse). GreenLantern (ModuleScript) patched: Green rocket/hammer/meteors/car/truck use GL230.Build with the old part builds as fallback; dissolve() fades Aura230 shells and scatters the pieces. Clips: ReplicatedStorage.SpiderCombat.LanternClips230, installed by SpiderG215Motion (keeps existing choreography contacts, updates duration). Backups ServerStorage.GreenLantern_pre230, SpiderG215Motion_pre230. Corps skins untouched. Not yet playtested.


## Research session 4 — 2026-10-15

[Flash orbital scale and Lantern construct staging](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Flash%20orbital%20scale%20and%20Lantern%20construct%20staging.md) adds 32 inspected stills and original production guidance. Existing user-provided Injustice clip; construct sequence sampled, current Mogo implementation not tested. Research only; no live animation or gameplay changes.

<!-- knowledge:character-research -->
## Character research route

[Version-specific research dossier](../Quality%20Expansion/Characters/Green%20Lantern.md) · [Character production questions](../../14%20Studio%20Production/Knowledge/Topics/Character%20identity%20and%20roster%20research.md)

Research proposals are separate from historical implementation notes. Check current owner rules and live code before using old move values.
<!-- /knowledge:character-research -->

**Revision C (2026-10-17, owner: Mogo blast is the ending, much larger, angled, longer)**: 40 s, damage 32.00 (config retime GreenLantern 40/32). Beats: opening unchanged to the chains (11.4), battery 11.9-17.6, construct dragon 17.6-25 (breath 23.6 is a hit, not damage) dissolving into a lantern prison, Mogo charge 25-31.2 (Mogo raised to (420,1100,-1500) r950 so it looms overhead; low wide establishing shot; GL + Corps raise rings; charge rings; battery retires 28.4-30.4), MOGO BEAM fires 31.2, contact 32.00, sustains to 35.0, gone 35.8 - descends ~35 deg, 974 studs long, layered core r22 (saturated green) / halo r40 / sheath r48 / spiral bands / travelling pulse rings / muzzle flare / deck impact flare + 4 staggered shockwave rings + crater; shots V1 high three-quarter full beam, V2 low looking up the beam, V3 impact from ~186 studs, V4 wide; aftermath crater + "Sector secure. Stand down.", cover 39.5. Previewed: establishing, V1, V2, V3 read. Backups ServerStorage *_preRevC, LanternStage253_preMogoUp.
