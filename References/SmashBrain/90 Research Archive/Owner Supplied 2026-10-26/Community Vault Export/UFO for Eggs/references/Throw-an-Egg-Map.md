> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 7
updated: 2026-10-16
tags: [ufo-for-eggs, reference, map, throw-an-egg, world-builder]
---
# Throw an Egg - THE MAP (hub, launch area, lane, zones) + build spec for us
Owner order 2026-10-16: "look up how the map looks in Throw an Egg using ffmpeg, we need the map to look like that ... the launching area and different areas are structured really well." Research only (no Studio, no code). Companion notes: [[references/Throw-an-Egg-Look|Throw-an-Egg-Look]] (plot + HUD), Throw an Egg 1to1 Reference (stalls, prices, distances), [[references/Owner-Look-Assets|Owner-Look-Assets]] (Studs variant + lighting).

**Game:** "[🦈] Throw An Egg!" place **90796158856427**, universe 10766687809, group "1K CCU slop", 5-player servers, 2.44M visits, 3.4K playing (VERIFIED games API 2026-10-16).
**Videos (480p, scratchpad only, frames by ffmpeg scene-change 0.25 + every 30 s, then 1-2 fps on 4 flights):**
| Key | Video | Why |
|---|---|---|
| T8 | `t8NNj9qsa1w` Superlex Plays "Starting Over as NOOB with OP HACKER WEIGHT" (2026-10-14) | best hub views, arch, plains->desert |
| RT | `RTp20KKQMsM` BemmyBlox "throwing EGGS a TRILLION FEET" (10-09) | overhead flights 283 m -> 2,309 m, Beach, Hacker |
| 6B | `6BCVoVnAsJI` CurryBlox "Starting Over with OP SECRET" (10-11) | safe-zone text, mushroom -> candy pool border |
| 59 | `59tSrdaA2QU` RocaSlow (ES) "forbidden zone" (10-14) | snowy, sakura, volcano |
| F1 | `f1Zx_o7UOi8` creptiez (10-09) | chevrons, throw-zone view down the lane |
| XB | `xbkKsGcUkVw` MBT "Basic Overview" (10-16) | landing crater, water strips |
| UJ / 2J | `UJIj0eVe2Uc`, `2j-DaAwy3hc` | stalls row, sand zone looking back |
Frames saved: `Reference Images\UFO for Eggs\video\TAEMAP_01..28_*.jpg` (960 px). Gold / Toxic / Rainbow **events recolour the whole map** (all-yellow, grey, pastel) - frames during events were ignored for colours.
**Legend:** VERIFIED = seen in a frame (video key + mm:ss). ESTIMATE = measured against a 5-stud avatar / pines / stud tiles, confidence H / M / L. Hex = averaged video pixels (TAE's own lighting) unless marked "base for us".

---
## a) Whole world from above (top-down, lane = up)
```
                         (light lavender-blue void #CBD3F3, no ground, no ocean under the lane)
                    ...  13 zones continue, 250 m each, to PREHISTORIC (3,000 m+)  ...
         ##########|  VOLCANO  salmon floor, lava band  |##########
         ##########|~~~~~~~~ water strip (each border) ~~|##########
         wall-top  |  SNOWY / DESERT / FOREST ...        |  wall-top      <- each wall = solid block ~25 wide,
         shoulder  |                                     |  shoulder         red inner face ~20 high, flat themed
         (themed:  |~~~~~~~~ cyan water strip ~10 deep ~~|  top with pines/   top with props, outer edge stepped,
         pines,    |  PLAINS 0-250 m  lime, pines on     |  rocks)           then void
         rocks)    |  both edges, purple rocks           |
         ##########|  sand THROW ZONE / "Safe Zone" text |##########
   red hub wall ===[]==== ARCH: 2 grey pillars + 4 black bars + orange event sign ====[]=== red hub wall
                   sand band continues across the hub front (~20 wide) past the stalls
   [Leaderboards x2]  [Speed] [FreeRewards] [Weights] [Trails]  [King Shark / Qilin LIMITED statue]
        (stone slabs)      stalls in one row, rings in front                (red plinth)
                       open lime studded hub floor, white chevrons (tutorial) pen -> sand
      [PEN 1]   [PEN 2]   [PEN 3]   [PEN 4]   [PEN 5]     one row, gates face the lane, sign + EQUIP pad at each gate
   ======= red back wall ~20 high, grass top terraced outward, stepped pines; cyan sea line at the horizon =======
```
| Piece | Size | Conf. | Evidence |
|---|---|---|---|
| Hub (whole base) | ~300 x 150 studs | L | T8 0:51, 2J 0:30 - never seen in one shot |
| Pens | 5 in one row, ~40 x 34 each, ~12-15 apart | M | T8 1:30 (TAEMAP_27) |
| Pen -> sand walk | ~60-100 studs (~8 s at Speed 24) | M | F1 0:03-0:12 |
| Stalls row | ~12 x 10 bases, ~12-14 centre to centre, between pens and sand | M | UJ 1:22 (TAEMAP_26) |
| Sand band (hub part) | ~20 deep, runs across the hub front past the stalls to the lane | M | T8 0:51 (TAEMAP_01/02), 2J 0:30 (TAEMAP_28) |
| Lane inner width | **~60-70 studs** (~12-14 avatars) | M | F1 0:14 (TAEMAP_05), RT overhead |
| Lane wall | red face **~20 high** (4 avatars), solid block ~25 wide, top = themed shoulder | M | TAEMAP_05, TAEMAP_08 |
| Zone length | **250 m** each, 13 zones (counter VERIFIED); 1 m ~ 1 stud judged from overhead (zone ~4 lane widths) | M / L | RT 9:54-9:57 (TAEMAP_08-13) |
| Water strip at each border | full lane width, **~10-12 deep** along the lane | M | TAEMAP_07, TAEMAP_08 |
| Beyond the edges | lane floats in a pale lavender-blue void; hub ringed by walls, cyan sea line far away | H | TAEMAP_08, TAEMAP_10, TAEMAP_01 |
- Spawn: at your own pen (VERIFIED F1 0:00, 6B 0:00). No spawn pad visible.

## b) The LAUNCH AREA ("Throw Zone" = "Safe Zone") in detail
VERIFIED frames: TAEMAP_02, 04, 05, 06, 28 (F1 0:14, 6B 0:16, T8 0:51/2:39, 2J 0:30).
- **Shape:** one sand rectangle = the first part of the lane between the two red walls (full lane width ~60-70) **plus** a ~20-deep sand band that crosses the hub front and wraps past the stalls. Depth inside the lane **~40-50 studs** (EST M). Flat, same height as hub floor (no step, no ramp - VERIFIED, players walk straight on).
- **Floor:** sand-yellow studs **#F5DC7A-#FDF27E**, big stud tiles like the hub (VERIFIED). Lane grass starts with a straight hard edge (no blend) - TAEMAP_05.
- **Markings:** giant floor text **"Safe Zone"** (white, thick black outline, ~6-8 studs tall letters, ~50 long) + a **red/orange shield badge** with a white star to its left; text reads for a player walking IN from the hub (VERIFIED 6B 0:16, TAEMAP_04). No lanes, no pads, no lines - players stand anywhere on the sand.
- **Arch at the lane mouth:** two grey stone pillars (~6 x 6, ~30 high, EST M) on top of / just inside the hub front wall, **4 black horizontal bars** spanning between them (~lane width + 20), and a **big orange board** in the middle with dark X-brace corners showing "Gold Event In: 26:36" (event timer = the arch's sign). VERIFIED T8 2:39 (TAEMAP_06), UJ 0:04.
- **Edge decor inside the sand area:** stepped voxel pines (4-5 tiers, ~10-14 tall) and purple 2-tier rock stacks along both walls, 1 every ~15-25 studs; the middle stays empty (VERIFIED TAEMAP_05).
- **What you see from it:** a straight corridor to the horizon - red walls left/right converging, a line of pines on both edges, the first **bright cyan water strip** ~100 studs ahead, and the next zones' colours/props stacked behind it; sky = big cartoon clouds (VERIFIED TAEMAP_05, TAEMAP_07). The far zones peek over the walls as coloured blobs, so the player always sees "more stuff ahead".
- **Queueing:** none. Up to 5 players stand side by side on the sand and throw at will (VERIFIED F1 0:14, two players). Throw button appears when you stand on the sand.
- **Safe line for the chase:** the tsunami stops at the sand; reaching the sand = safe (store text + "Escape the Tsunami!" runs end there). The danger comes **from the far end of the lane toward the hub**: the wave spawns at/after the next border ahead of the landed egg (label "Normal / Fast / Extra Fast" floats over the water strip ahead - VERIFIED TAEMAP_07, 18, 21, 23).

## c) Each zone (order = the top zone bar, VERIFIED XB 0:52 TAEMAP_15)
Common to ALL zones (VERIFIED in every flight frame): same red inner wall faces; wall-top shoulders and floor recolour per zone; one strong colour per floor; props are chunky voxel models (stepped tiers, 2-4 colours); decor sits mostly along the two wall edges + a few in the middle; the middle line stays mostly open so the egg path is readable; zone name only in the HUD bar + egg name (no floor text, no gate sign in the lane).
| # | Zone (m) | Floor (video hex) | Terrain / border into it | Decor (density) | Landmark | Frames |
|---|---|---|---|---|---|---|
| 1 | Plains 0-250 | lime studs #AAE71F | flat; starts at the sand edge; a cyan stream mid-zone (~120 m) | stepped pines both edges, purple rock stacks (MED) | first water strip | TAEMAP_05, 07, 15 |
| 2 | Forest 250-500 | darker green #7CC23A EST | flat; **cyan water strip** border | denser pines, bushes (MED-HIGH) | - | TAEMAP_16 |
| 3 | Desert 500-750 | orange-yellow sand #F2B24E EST | flat; water strip | **stepped pyramids** on wall tops, cactus, orange mesas, pink crystals (MED) | pyramids | TAEMAP_08, 09, 16 |
| 4 | Snowy 750-1000 | white #FEF2F2 | flat; water strip (pale) | frosted blue + pink voxel trees, snowmen (MED) | snowmen | TAEMAP_10, 17 |
| 5 | Underwater 1000-1250 | pale sand/cream, cyan accents | flat | kelp, orange/purple coral (MED) | - | TAEMAP_14 |
| 6 | Mushroom 1250-1500 | dark olive #6C8349 | flat; **recessed blue pool** border with light curb | giant red-cap mushrooms on pink stems, stone slabs (MED) | big mushrooms | TAEMAP_11, 18 |
| 7 | Candyland 1500-1750 | pink #F5A8D8 EST, curb #FCCFFF | pool border | cupcakes, lollipops, chocolate bars, pink wall tops (HIGH) | giant cupcakes | TAEMAP_18, 19 |
| 8 | Sakura 1750-2000 | lime | water strip | red/black torii, bamboo, pink blossom trees, **hot-air balloons in the sky** (MED) | torii row | TAEMAP_12, 20 |
| 9 | Volcano 2000-2250 | salmon-red #C7365F | **yellow lava band** #EDBE63 across the lane | black dead trees, brown stepped rock mounds (LOW-MED) | lava band | TAEMAP_13, 21, 22 |
| 10 | Space 2250-2500 | mauve-pink | flat | purple rock stacks, planets/ringed globes (LOW-MED) | planet | TAEMAP_13 (2,309 m) |
| 11 | Beach 2500-2750 | cream #FEFFCA + light cyan curb strip along the wall base | recessed pool with grey rim into Hacker | palms, purple rock stacks (MED) | pool | TAEMAP_23 |
| 12 | Hacker 2750-3000 | charcoal + neon green binary decals | - | yellow/black striped cones, wall panels with green code + lock icons (HIGH) | code walls | TAEMAP_24 |
| 13 | Prehistoric 3000+ | brown/jungle EST | - | jungle trees; "WORLD 1?" board at the end (older note) | - | not seen this round |
- **Borders (VERIFIED):** early zones = flat bright cyan strip flush with the floor (#55E3D7-#7FFFFA, ~10-12 deep, full width). Later = a recessed pool (darker blue tiled water #818ED0 or teal #81B3B1) with a 1-2 stud lighter curb on the far side. Volcano uses a lava band instead of water. No arches, no signs, no floating text at borders; the floor colour change + water strip IS the border. The HUD zone bar is where the name lives.
- **Egg / pet spots:** none built into the map - the egg lands anywhere on the lane and makes a crater of tilted floor-coloured stud blocks (VERIFIED TAEMAP_15). Luck rings ("2x Luck!", cyan/yellow/pink, ~15 across) float above the lane in flight (VERIFIED TAEMAP_08, 12).
- **Sky / fog:** same bright cartoon sky everywhere; no per-zone fog (VERIFIED). Distance fades to a pale lavender haze (TAEMAP_08-14).

## d) Style rules (why it "looks nicer" than ours)
1. **Narrow, walled lane.** ~65 wide with ~20-high walls (ratio ~3:1) feels like a track; ours is ~520 wide with low checker walls (V3_strip) = an empty field.
2. **Walls are scenery, not fences.** Thick solid red blocks with flat **grass-topped shoulders carrying trees/rocks**, terraced outward. Ours: thin beige checker panels with nothing on top.
3. **Props everywhere along the edges.** A pine or rock every ~15-25 studs on both sides from the sand onward. Ours: zero props on the strip.
4. **Clear repeating rhythm.** Every 250 m: new floor colour + water strip + new prop set + new wall-top colour. Ours: one green 1,400-stud field.
5. **One strong colour per surface**, studs on everything, no checker on the lane floor (checker only on hub/plots in SAE). Big stud tiles, chunky stepped (voxel) props, no smooth meshes, no thin details.
6. **Launch area is simple:** sand + giant "Safe Zone" text + shield + overhead arch with a big sign. Ours: sand band with 6 blue pads, a white line, a red line and small black floor text - busier and smaller.
7. **Depth cues:** converging red walls, a pine line, cyan strip, and the next zones' colours visible at the horizon.
8. Lighting: flat bright day, saturated (their place). Ours has the owner's preset (Saturation +0.7, cyan outdoor ambient) - so we must use the V3 base colours (Owner-Look-Assets) not their video hexes.

---
## e) BUILD SPEC FOR US (world-builder agent: follow in order)
Rules: copy structure + look, never their assets/models/scripts. Every part uses the owner's **Studs** MaterialVariant (`MaterialService.Studs`, Material Plastic + MaterialVariant "Studs"); hub floor + plots keep the Build-a-Nest checker overlay; **lane floor: no checker** (TAE). No Lighting changes. Build in EDIT via UfoWorldBuilder only. After the build: `roblox-map-checker`, capture from the launch area + 3 overhead shots, compare with TAEMAP_05 / 08 / 01, save.
Colours below are **base colours for our lighting** (start values, ESTIMATE): verified V3 values reused where they exist; every new colour must be checked by a Studio capture next to the TAEMAP frame and nudged +-10 %.

**0. Config first (code agent, not the map agent - needs TUNING + C.WORLD + check.ps1):** narrow the corridor: `CORRIDOR_HALF_WIDTH 260 -> 80` (inner 160), `LANE_SPACING 40 -> 22` (6 pads span 110), `HUB_HALF_WIDTH` stays 300. Keep `SAFE_GATE_DISTANCE 60`, start line z 0, forward -Z. Guardian/escape bounds read CORRIDOR_HALF_WIDTH - rerun selftest. (Ratio rule from TAE: inner width ~3x wall height, ~1/2 to 1/4 of a section length; our UFO is bigger than their egg, so 160 instead of 65.)
1. **Lane walls (whole strip, z 0 .. -STRIP_END):** each side one solid block run: inner face at |x| = 80, **30 wide**, **50 high** (WALL_HEIGHT 45 -> keep 45-50), segment every 50 studs (avoid long single parts; no z-fighting at joins - overlap 0, butt-joined). Inner face colour **TAE red** base **#E06A5E** (EST; V3 terracotta #FA9A74 rendered too orange - test both). Top = 1-stud "shoulder" plate in the zone's wall-top colour, then outward 2 stepped terraces (each 8 wide, 6 lower) and a raw outer edge; nothing beyond (void). Wall inner face: no checker overlay.
2. **Launch area (z +22 .. -60, the existing LaunchPlaza):** one sand plate full corridor width + a 24-deep sand band continuing across the hub front (x -300..300, z +22..+46) past the stalls. Sand base **#F5C584** (V3 verified). Remove the white centre line + the small black floor texts. Add ONE giant floor text "LAUNCH ZONE" (white, 8-stud letters, black 0.6 outline, reads walking in from the hub) at z -15 with a red shield badge (#B8463F base, white star) to its left; and "SAFE ZONE" (reads coming home) just inside the gate at z -50. Keep the 6 launch pads (they are gameplay) but make them flush 0.2-high navy #2A3446 plates with a thin white rim, 10 x 10, no glow - so the area reads as "sand + text", like TAEMAP_04.
3. **Arch over the mouth (z 0):** 2 grey pillars **8 x 8 x 40** (#8A8C96 base) standing on the wall tops at |x| = 96; **4 black bars** (#2A2A30, 2 x 2 each, y 26/30/34/38) spanning pillar to pillar; centre **orange board 70 x 14 x 2** (#F08A3A base, dark-grey 2-stud frame + X-brace squares at the corners) at y 32, SurfaceGui both sides: "UFO LAUNCH" (or event timer later). Replace the current gantry/banner.
4. **Pen -> sand guide:** white floor chevrons (5 x 3 V shapes, 0.1 high, every 6 studs) from each pen gate to the sand band (tutorial-style, TAEMAP_03).
5. **Edge decor in the launch area:** stepped voxel pine (see 9) every 20 studs along both walls inside the sand area, purple rock stacks between; the middle 110 studs (pads) stays empty.
6. **Safe line:** keep SafeGate at distance 60 (invisible plane). Visual = the sand -> grass edge (hard straight colour change) + a 2-stud red strip flush in the floor (#B8463F). No extra posts or SAFE signs on the walls.
7. **Zone sequence (lengths from C.ZONES, order Farm/Forest/Desert/Frozen/Dino):** each zone = sections of **~250 studs** (TAE rhythm). Inside a zone, section borders = a thin 6-deep flush stream (zone water colour) + a slight floor shade change (alternate base and base x0.94). At a REAL zone border: a **12-deep water strip** (full width, flush, 0.2 lower than the floor, Studs variant, colour below) + floor recolour + wall-top recolour + new prop set; NO floor text, NO gate arch (TAE has none - the HUD zone bar names it). The existing "PIP PASTURE" floor title + banner arch at z 0 are removed.
8. **Per-zone look (floor / wall-top / border water / props / landmark every ~500 studs):**
   | Zone | Floor base | Wall-top | Border water | Props along edges (1 per 18-25 studs each side, + 1 in the middle every ~60) | Landmark |
   |---|---|---|---|---|---|
   | Pip Pasture (=Plains) | #ADDC5E (V3 floor) | #A6DE62 (V3 lip) | #6CBAD2 (V3 water) | stepped pines, purple rock stacks #8C7AA8, small hay bales | red barn + windmill on a wall top |
   | Mossy Hollow (=Forest) | #6FB04E | #5E9E46 | #6CBAD2 | dense pines 2-3 per cluster, bushes, logs, small mushrooms | giant hollow tree stump |
   | Sunny Dunes (=Desert) | #F0C27A | #E8A860 | #6CBAD2 | cactus (3-tier), sandstone rocks #D99A5A, bones | **stepped pyramids** on wall tops |
   | Frosty Peaks (=Snowy) | #EEF2F6 | #DDE8F2 | #96C9DA (pale ice) | frosted pines (white tiers on blue #9CC0E0), snowmen, ice blocks | ice castle/igloo on a wall top |
   | Stomp Valley (=Prehistoric) | #9A8256 | #6E9A48 (jungle) | **lava band #E8B060** instead of water | ferns, jungle trees, dark stepped rocks #5F4A44, bones/ribs | volcano cone + dino skull |
9. **Prop kit (blocky, Studs on every part, max ~12 parts each):** stepped pine = trunk 2x4x2 #9A5A36 + 4 square tiers (10, 8, 6, 4 wide, 3 high each) foliage #78B929 base (EST) - total ~16 tall; rock stack = 2 tiers (6x2x4 + 4x2x3) offset; cactus = 2x10x2 + 2 arms; snowman = 3 cubes; torii-style details NOT needed. Cluster 1-3 props, random yaw in 90 deg steps, keep 6 studs from the wall face. Anchored, CanCollide false for anything under 4 studs, CastShadow on.
10. **Floor:** lane floor parts 160 wide x 250 long per section (one part per section, top y = 0), Studs variant, solid colour (no checker overlay on the lane). Hub floor + plots keep the checker overlay.
11. **Luck-ring style markers (optional, later):** if we add flight bonuses, floating rings ~15 across over the lane (TAEMAP_08) - IDEAS_BACKLOG, not now.
12. **Beyond the edges:** remove the outer skirt beyond the wall terraces so the strip floats over the void like TAE (the owner's sky + fog do the rest); the hub keeps its walls with grass-topped terraces + pines on top (back + sides), like TAEMAP_01.
13. **Stalls / boards (when they exist):** one row between the pens and the sand band, ~14 apart, each with a coloured floor ring in front (TAEMAP_26); leaderboards = 2 grey stone slabs near the hub corner by the lane (TAEMAP_25).
14. **Budget + checks:** <= ~2,500 parts for the 5 zones (props are the bulk); merge nothing into unions; run `roblox-map-checker` (walls not climbable, no floating props, no z-fighting at water strips - water top 0.2 below floor, sides overlap 0); capture from the sand (camera at pad height looking -Z) and compare with TAEMAP_05: you must see converging red walls, a pine line on both edges, the cyan strip ~100 ahead, and the next zone's colour beyond.

## Open (footage that would settle it)
True overhead of the hub (exact pen/stall positions), the arch from the side (pillar height), the Prehistoric zone + the lane end, whether 1 m = 1 stud. Owner can screenshot these in-game in a minute.
