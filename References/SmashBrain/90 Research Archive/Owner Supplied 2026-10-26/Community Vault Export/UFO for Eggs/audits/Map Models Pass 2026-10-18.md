> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-18
tags: [ufo-for-eggs, map, models, world-builder, alive]
---
# Map Models Pass 2026-10-18 (world builder seat, round 4)
Owner: "Improve ALL map model designs ... more animated ... more attention to detail" (FB items 20, 24-26, 37, 38) + "remove all arrows on the floor (only tutorial arrows stay)".
Code: `.tools\UFOForEggs\UfoWorldBuilder.luau` (V15 comments). References: [[references/Throw-an-Egg-Models]] (A5-A9), TAEMAP_01/25/26, TAEMOD_19/40/44, MAP2_07/16/17.
Grades vs TAE: **A** = at TAE quality, **B** = fine, **C** = weak (redesigned this pass = **R**), **N** = new this pass.

## 1. Inventory (every model type the builder makes)
| Model | Where | Parts | Grade before | Now | Note |
|---|---|---|---|---|---|
| Stepped pine (pineT S/M/B/W, giant, frost) | all zones | 5-13 | A | A | TAE recipe (MAP2_17) |
| Hub wall pine (pine) | hub wall tops | 10 | A | A | sways (UfoAlive_Sway) |
| Rock stack (rock3 / hub rock / pebble / rock1) | all | 1-5 | B | B | rock rows read like TAE wall-foot boulders |
| Bush | Farm/Forest/Jungle/Lagoon | 2 -> 3 | C | **R** | 3 offset lumps, 2 greens |
| Broadleaf tree (bigtree) | Forest | 4 | B | B | |
| Mushroom (bigmush) | Forest/Jungle | 5 | B | B | |
| Log (log2) | Forest | 2 -> 6 | C | **R** | rings both ends, moss strip, red mushroom |
| Mesa / pyramid / mound / tiers | Desert/Dino | 3-5 | B | B | |
| Grass mound (gmound) | all | 3 | B | B | |
| Cactus | Desert | 5 -> 6 | C+ | **R** | pink bloom cap |
| Crystal cluster | Desert / Frozen hero | 4 | B | B | |
| Ice (ice2) | Frozen | 2 -> 4 | C | **R** | shard cluster on a snow slab |
| Snowman | Frozen | 4 -> 10 | C | **R** | eyes, carrot nose, scarf, brim, stick arms |
| Dead tree | Dino | 4 -> 6 | C+ | **R** | root flare + twig |
| Bones (bones2) | Desert/Dino | 4 -> 6 | C | **R** | cartoon knob ends on both bones |
| Fern (fern / fern3) | Dino | 2-3 -> 4 | C | **R** | 4-frond fan |
| Lava crack / volcano / hero volcano | Dino | 3-7 | B | B | |
| Palm / coral / kelp / beach ball | Lagoon | 3-8 | B | B | |
| Bamboo / torii / big leaf / vine block | Jungle | 3-5 | B | B | |
| Banana tree | Jungle | 4 -> 8 | C | **R** | leaf crown + 4 drooping leaves + 2 bunches |
| Lollipop / cupcake / cane / cone / choc / candy tree | Candy | 2-10 | B | B | |
| Gumdrop | Candy | 2 -> 3 | C | **R** | 3-tier with sugar tip; colour from position (was math.random = changed every rebuild) |
| Floating island | beyond shoulders | 2-4 | B | B | |
| Windmill (hub x3, Farm x3) | hub back wall, Farm | 15 | A | A | Blades Spin, Axis/Speed attrs kept |
| Hot-air balloon | sky | 14 | B (did not move) | **R** | tag fixed: UfoAlive_Drift + AliveAmp/AliveSpeed (Bob culled at 150 and ignored Amp) |
| Planet | Lagoon+ sky | 7 | B | B | |
| Farm barn landmark | Farm wall top | 4 -> 22 | C (roof was a V!) | **R** | roof wedges fixed, X-door, loft, corner trims, silo + dome, hay bales, spinning weathervane |
| Forest stump landmark | Forest | 5 -> 15 | C | **R** | 2nd root, door + knob, glowing window, 2 mushrooms, fireflies |
| Desert pyramids | Desert | 4 each | B | B | |
| Frozen ice castle | Frozen | 10 -> 35 | C | **R** | 8 merlons, gate arch, 4 waving flags |
| Dino volcano + skull | Dino | 4 + 5 -> 15 | C (skull) | **R** | horns, teeth, nostrils, brow |
| Lagoon lighthouse | Lagoon | 12 -> 18 | B | **R** | turning light beam (Spin) + flag |
| Jungle temple | Jungle | 14 -> 21 | B | **R** | 2 fire torches (Pulse) + fireflies |
| Candy cupcake + gingerbread house | Candy | 16 | B (house roof V) | B | house roof wedges fixed (same bug as the barn) |
| Water stream / border paving / curbs | all borders | 3-40 | B | B + **N** buoys | 1 bobbing buoy per stream (not Dino lava / Candy chocolate) |
| Strip walls / shoulders / hub walls | all | - | A | A | |
| Gantry arch + board | lane mouth | ~30 | B | B + **N** | 2 waving flags on the pillar caps |
| Safe Zone floor sign + safe strips | sand | - | A | A | |
| Launch pads | sand | 2 each | B | B | |
| Pen fences / gates / Unlock boards | plots | - | A | A | TAE rail + X-brace |
| Pen sign + EquipPad | plots | 5 | A | A | |
| Trainers (Thrust / Flight station) | plots x5 | 13 -> 15 | C (white chevrons) | **R** | chevrons REMOVED; end rollers, slats, side panels, tilted glowing screen (Pulse), handle bar |
| Nest (HatchSpot) | plots | 2 | B | B | |
| Stalls x4 (Speed/Thrust/UFOs/Sell) | hub | ~40 | A | A + **N** | spinning glyph sign on a pole over every awning (Spin) |
| Fuse machine | hub | 30 | A | A | |
| Free Rewards chest | hub | 35 | A (V13) | A | |
| Showcase plinth (item 25) | hub | 14 + creature | B | **R** | creature centred on the step (VERIFIED capture); sign raised onto the plinth edge + tilted, rope lowered (the rope crossed the $/s line) |
| Leaderboards x6 (item 24) | hub | 12 each | A (V13) | A | podium removed earlier |
| Fountain | hub walkway x -40 | - | - | **N** | basin (collides) + 8 rim blocks, pedestal, bowl, glowing jet (Pulse), drop emitter Rate 5, sparkle |
| Flower garden + butterflies | hub walkway x 48 | - | - | **N** | planter, 6 flowers, 2 butterflies (Bob), fireflies |

Redesigned (R): 18 (bush, log, cactus, ice, snowman, dead tree, bones, fern, banana, gumdrop, balloon motion, barn, stump, castle, skull, lighthouse, temple, trainers, showcase sign). New (N): fountain, garden + butterflies, flags x7, stall toppers x4, buoys x~30, firefly anchors x4, weathervane, beacon.

## 2. Floor arrows (items 20 / 30)
- Trainer belt chevrons (the last builder-made floor arrows) removed - VERIFIED (capture V15_map_hub / V15_map_pens: belts show rollers + dark slats only).
- No `UfoChevron` parts are built (H.chevPath unused since V13); the tutorial's client arrow is untouched. VERIFIED by grep (no chevPath call).

## 3. Animation (UfoAlive tags, all phone-safe through UfoAlive's cull + budget)
| Tag | Count in World | What |
|---|---|---|
| UfoAlive_Drift | 23 | balloons (fixed from Bob) |
| UfoAlive_Spin | 12 | 6 windmill blades, 4 stall toppers, weathervane, lighthouse beam |
| UfoAlive_Sway | 59 | hub pines, awnings, 14 flag cloth strips |
| UfoAlive_Bob | 28 | buoys, 2 butterflies |
| UfoAlive_Pulse | 13 | trainer screens, fountain jet, temple flames |
| UfoAlive_Sparkle | 4 | fountain, garden, stump, temple |
VERIFIED (Play, client): topper turned 91 deg in 1.5 s, balloon basket moved 1.3 studs at 330 studs away, butterfly 1.1, gantry flag 5.5 deg when within 150 studs (culled further away = by design).

## 4. Checks
- Parts: 13,770 (was 12,554; budget <= 14,000; first try 14,024 -> trimmed fern tuft, bush berry, hat band, log cores). VERIFIED (build return).
- Connectivity (local/model_connectivity.luau, World models): 125 models, 0 detached, 0 hidden. Loose redesigned parts (2,929, AABB touch test): 0 isolated. VERIFIED.
- Map checker (step 4): 0 HIGH, 0 MED; LOW rows = the known by-design ones (awnings on posts, balloons, stall counters, leaderboard plinths). Overlap scan: 0 z-fight pairs. VERIFIED.
- Selftest PASS 500 (Play). Console: no builder / Alive errors (only the known sound-permission warnings). VERIFIED.
- local\check.ps1: CHECK PASS. VERIFIED.
- Screenshots: `Screenshots\V15_map_hub.jpg`, `V15_map_pens.jpg`, `V15_map_frozen_castle.jpg`, `V15_map_dino.jpg`, `V15_map_jungle.jpg`, `V15_map_closeup_snowman.jpg`, `V15_map_closeup_fountain.jpg`, `V15_map_barn.jpg`, `V15_map_stalls_showcase.jpg` (stall toppers moved behind the name after that shot - UNVERIFIED by a new capture).

## Open / not done
- Emoji glyphs on the toppers (⚡ 🔥 🛸) rendered in Edit captures as small icons - readability on phones UNVERIFIED.
- Flags animate only within 150 studs (UfoAlive Sway cull); far castle flags are static from the lane middle. ASSUMED fine (phone budget).
