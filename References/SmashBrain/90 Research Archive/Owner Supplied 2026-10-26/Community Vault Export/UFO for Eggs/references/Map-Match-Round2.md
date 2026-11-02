> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
updated: 2026-10-17
tags: [ufo-for-eggs, reference, map, throw-an-egg, world-builder, round2]
---
# Map match - round 2 (new angles + same-style games + build techniques) vs our V8
Owner: "research the map and match it to references you find." Research only (no Studio, no code). Builds on [[references/Throw-an-Egg-Map|Throw-an-Egg-Map]], [[references/Throw-an-Egg-Visual-Bible|Throw-an-Egg-Visual-Bible]], [[references/Same-Style-Games-Visuals|Same-Style-Games-Visuals]] - recipes there (pine 8.1, rock 8.2, wall 8.7 ...) are still valid; this note only adds what the NEW footage shows and what V8 still lacks.
Labels: **V** = seen in a frame (file named), **E** = estimate (vs the 5-stud avatar / stud tiles, H/M/L confidence). Hex = **base colour for OUR lighting** (owner preset: Saturation +0.7, cyan ambient -> pick ~10-15 % less saturated than the video) unless marked "video".

## Sources (all NEW, not used in earlier notes; 720p, scratchpad only, nothing run)
| Key | Video / page | Why |
|---|---|---|
| RP | `RPvIbVZRF4M` PedroPlaysOficial (PT) 2026-10-16, 20 min 720p | **egg-return camera flies low over every zone 9 -> 1** (the angle we lacked), overhead flights at 129 / 540 / 783 / 1,642 m, Space + Volcano zones, pens from above |
| U6 | `U6mp8OiXHqI` G0Dx 2026-10-13, 25 min 576p | **UPD 2 build** (zone bar = 13: Plains, Forest, Desert, Snow, Underwater, Mushroom, Candyland, Sakura, Volcano, Space, Beach, Hacker, Prehistoric), hub stalls + King Shark, pens |
| OB | `Ob2eeLAKJXo` Ynot (portrait mobile stream) | skimmed only - 360 px wide, low value |
| BIKE | Bike For Egg! (universe 10766620257) video `jEW-4WI98B0` | terraced canyon walls, zone-themed cliffs |
| SWING | Swing For Eggs (10763764817) video `lBVrF8FMaK0` | big 2-tone checker floor, white chevron stripes |
| STONE | +1 Stone Skipping (10765298801) video `gKrH3PWfsVE` (World 6) | glowing crack/flagstone floor, giant "THROW ZONE" floor text |
| DH | DeHapy "How to Build PRO Roblox Maps!" `I-AB6pJ-y5g` | cliff-wall strata technique, boulders at the wall foot |
| TR | SeeProDude "Classic Stylized Trees" `3EtQNYzp36w` | Studs "Universal" texture on all faces, two-tone trunk sleeve |
| DevForum | [How to Make a Simulator Map pt 1](https://devforum.roblox.com/t/how-to-make-a-simulator-map-part-1/1343396), [Any tips for Poly Building?](https://devforum.roblox.com/t/any-tips-for-poly-building/1555992) | only generic tips (duplicate + rotate border pieces 45 deg, rock-lined paths, recolour props); no stud-lane showcase thread found |

**Live numbers (games.roblox.com, VERIFIED 2026-10-17 ~11:20):** Throw An Egg 90796158856427 **18,192 playing** (was 3.4K on 10-16), 2.79M visits, updated today. +1 Stone Skipping 51,825 / 51.1M. Bike For Egg 13,611 / 3.31M. Lift Rock For Eggs 13,236. Swing For Eggs 10,410 / 37.6M. Throw A Football 9,106. Drill for Eggs 7,716. Swim For Eggs 6,759. Store images of all of them are marketing art only (no map info).
**Best-looking picks:** (1) **Bike For Egg** - closest to us (lane + RUN!! chase + Steal-an-Egg pens) and the best walls (terraced canyon strata) of any game studied; (2) **Swing For Eggs** - calm big checker + brown wall; (3) **Stone Skipping** - only for the floor-crack motif + floor text (World 6 is neon-dark, not our style).

Frames saved: `Reference Images\UFO for Eggs\video\MAP2_01..40_*.jpg` (960 px; RP frames carry the streamer's webcam top-left).

---
## 0. The 5 things the new angles reveal (not in earlier notes)
1. **The lane is a thin strip on stilts over the void** (V MAP2_01, 03): red wall = a narrow slab (top ~6 wide, E M) standing on a **lower outer grass shoulder**; past the shoulder, **floating stepped "islands"** (grass top, red/brown sides, 2-4 tiers at different heights) and then sky-blue void. Ours: a flat grass plain at wall-top height running to the horizon (V8_2/3/4) - reads as a ditch in a field.
2. **Every border is a "crazy paving" band** (irregular flagstone/Voronoi tiles, 2 tones, light grout lines), full lane width **and continuing under the walls onto the shoulders** (V MAP2_01, 08, 13, 19, 20, 23, 25). Colour per pair of zones: cyan water (plains/forest/desert), ice-crackle white-blue (snow), lilac (volcano -> sakura), yellow-orange lava (volcano/space). Ours: thin 1-stud tape lines mid-zone (V8_2 cyan, V8_4 yellow), a striped blue pool (V8_5), a flat chocolate band (V8_7).
3. **Late zones are prop-heavy with BIG heroes** 15-40 studs (3-8 avatars): red torii legs + 20-stud bamboo + blossom trees (MAP2_09), giant tilted cone (MAP2_10), black dead trees + **hot-air balloons in the sky** (MAP2_07), **ringed voxel planets on the wall tops** + lumpy purple blob-rocks (MAP2_05/06), pink crystal spikes + orange mesas (MAP2_15), coral trees (MAP2_12). Ours V8_5-8: 3-5-stud palms, cupcakes and lollipops - tiny and sparse.
4. **One saturated floor hue per zone, never two neighbours alike** (V MAP2_07-16 in order): red, lilac pool, green, pink, olive, cream, white, white+blue, orange, yellow-lime. Ours: Lagoon and Jungle are both teal-green (V8_5 vs V8_6).
5. **UPD 2 did not change the layout** (V U6): same hub/arch/stalls/pens; new = King Shark limited statue + "Wants: Dog" NPC, Gold Event timer on the arch board, a purple flagstone pad at the start of Plains (MAP2_23), 13 zones in the bar.

---
## 1. Area by area (reference frame -> what ours lacks -> exact recipe)
Avatar = 5 studs tall. Our fixed numbers (UfoConfig C.WORLD): lane inner |x| = 80 (160 wide), WALL_HEIGHT 22, WALL_THICK 30, SECTION 250, zones 1,000-1,750 long. All parts Plastic + MaterialVariant Studs, anchored; decor CanCollide/CanQuery/CanTouch false.

### 1.1 Spawn / hub
- **Ref:** MAP2_24 (stalls, King Shark on red plinth, arch board "Gold Event In"), MAP2_32 (pen -> stalls row -> arch), TAEMAP_01/27 (earlier). Hub back/side walls carry terraced grass + pines on top (MAP2_24, 32).
- **Ours (V8_9, V8_14):** large empty lime between pens and stalls; leaderboards + Sell stall against the side wall far from the lane; hub wall tops have a few pines, no outer terraces.
- **Recipe:** pull the stall row to **one line 20-30 studs behind the pen gates, facing the pens**, 14 apart (TAE). Hub wall tops: 2 outer terraces (each 10 wide, 6 lower, grass #93C85F, side #C85A4E) with a pine every 15 studs on the top lip and every 25 on terrace 1 (MAP2_24). Corner by the lane: one **hero statue on a red stepped plinth** (3 tiers 14/11/8 wide x 2 high, #C9443C) - our Wobblechick or UFO on top, 12-15 studs tall (=King Shark slot). Density target: a prop or structure every <= 25 studs along every hub wall.

### 1.2 Plot row
- **Ref:** MAP2_31 (pens from above: big open fenced rectangles, thin red-brown fence, nothing inside but egg discs + pets), MAP2_33 (UPD2: pens side by side, stalls behind), MAP2_32.
- **Ours (V8_12, V8_14):** pens OK in fence style now; still navy boards on black legs inside/around, zebra pad, white/orange "showcase" bench (V8_14) clutter the row.
- **Recipe:** pen = fence only (posts 1x4x1 every 4, 2 rails 0.5x0.5, #8A4A32), floor = hub floor (no separate pen floor colour), **one** navy board on a 1.5x1.5 navy post at the gate + one yellow EQUIP pad (8x0.2x5, #F4E04A). Gap between pens 10-14 studs of plain lime. Remove free-standing boards that are not at a gate. From behind (back wall side) the row should read as: back wall with pines -> 5-6 fence rectangles -> stalls -> arch (MAP2_32). **Unknown:** true view from directly behind the pens (see "Could not find").

### 1.3 Launch area (sand / Safe Zone)
- **Ref:** MAP2_18 ("Zona Segura" read from the lane side, huge), MAP2_26 (plains lane from the sand), MAP2_40 (STONE: "THROW ZONE" letters ~ lane-wide on the floor).
- **Ours (V8_1):** "LAUNCH ZONE" black-outlined text ~1/3 lane width, thin; small orange shield; 4 yellow pads with white rims.
- **Recipe:** floor text **2x bigger**: letters 14-16 studs tall, word ~110 studs long (70 % of the 160 lane), white fill, black outline 1.2 studs, flat on the sand (SurfaceGui or decal on a 0.05 plate). Shield badge 18 wide, red #C9443C with white star, left of the text. Second text "SAFE ZONE" reading from the lane side at the gate (TAE reads it on return, MAP2_18). Pads: drop the white rim to a 0.5-stud darker-sand rim (#D9B25E) so the area reads "sand + giant text".

### 1.4 Arch
- **Ref:** MAP2_24 (board shows "Gold Event In 25:30" + 4 black bars), MAP2_32 (arch seen from the pens, pillars grey, top of hub wall).
- **Ours (V8_1):** matches structurally (2 pillars, 4 bars, orange board with X-brace). Gaps: pillars are blue-grey with a cap that reads like a chimney; board text is static "UFO FOR EGGS".
- **Recipe:** pillars #8F9098 (neutral grey, not blue), add a 1-stud darker band every 8 studs (stone courses), cap 2 studs wider than the shaft. Board text = a live line (next event / zone record / "Best: 3,240 m") - copy TAE using the board as the event clock.

### 1.5 Lane walls
- **Ref:** MAP2_01 (wall = narrow red slab over a lower outer shoulder), MAP2_16, MAP2_26; technique MAP2_27/28 (strata), MAP2_34/35 (BIKE terraced canyon).
- **Ours (V8_2/3/6):** one flat red face 22 high, top = grass plain flush with the wall top out to the horizon; face is one tone; ratio lane:wall = 160:22 = 7:1 (TAE ~3.5:1).
- **Recipe (per 50-stud segment):**
  - Inner face: raise to **34-36 high** (7 avatars) - keeps our 160 lane (UFO) but gets ratio 4.5:1. Colour #D9574C, plus **one 2-stud darker band (#B9473F) 6 studs above the floor** and a 1-stud lighter lip (#E9786A) under the grass cap = strata look (DH MAP2_27) without stripes.
  - Cap: 1.5-stud grass lip, overhang 0.75 inward, #8CC85A; wall top width **8** (not 30).
  - **Outer shoulder 12 studs lower** than the wall top, 40 wide, zone wall-top colour; pines/rocks on it (MAP2_01).
  - Outer edge: 3-5 **floating stepped islands** per 250 studs per side: blocks 16-30 wide, 8-20 tall, grass top + red/brown side, tops at random heights -10..+14 relative to the shoulder, 10-25 studs out from the shoulder edge, 20 % rotated 0/90 deg (MAP2_01, 03). Then nothing (void).
  - Optional (BIKE/DH technique): break the long face with **every 3rd segment pushed 1 stud in/out and 2-4 studs taller/shorter**, random yaw 0 deg (keep straight, TAE is straight) - only on the outer terraces, not the inner face.

### 1.6 Zone borders (BIG new item)
- **Ref:** MAP2_01 / 25 (cyan flagstone water, plains), MAP2_08 (lilac), MAP2_13 (ice crackle), MAP2_14/20 (blue water + ice blocks), MAP2_19 / 05 (yellow-orange lava flagstone), MAP2_23 (purple flagstone pad), MAP2_39 (STONE glow cracks).
- **Ours:** V8_5 striped blue pool with white curbs; V8_7 flat chocolate band; mid-zone 1-stud tape lines V8_2/4.
- **Recipe:** border band **20 deep** (4 avatars) x full width **incl. under the walls and across the outer shoulders**, top 0.2 below the floor. Surface = **our own flagstone texture** (generate a 512 px Voronoi "crazy paving" PNG: cells 40-80 px, 2 tones 8 % apart, 4 px light grout; upload with the Open Cloud pipeline; Texture StudsPerTileU/V = 24) over a base colour:
  | Pair | Base | Grout/light tone |
  |---|---|---|
  | Farm->Forest, Forest->Desert | cyan #4FC9DA | #A6EEF4 |
  | Desert->Frozen | blue #3E9FD8 + 3-4 floating ice cubes 4x4 #CFEFF8 | #9ED6F2 |
  | Frozen->Dino | ice crackle #DDEFF8 | #9FC8E6 |
  | Dino->Lagoon | **lava** #F0B24A | #FFE07A (plain, no Neon) |
  | Lagoon->Jungle | turquoise #46C7C0 | #9DEBE2 |
  | Jungle->Candy | lilac #A99BE0 | #D8D0F6 |
  Mid-zone section joins (every 250): replace the tape line with a **10-deep stream** of the same texture in the zone's water colour, or nothing. No white curbs, no stripes.

### 1.7 Zones 1-8 (ours) matched to TAE frames
Prop rhythm everywhere (TAE + BSE): along each wall foot 1 prop per 15-20 studs, a hero every 60-80 studs, middle band 1 cluster per 60 studs (never on the centre 20-stud flight line), wall tops/shoulders 3-4 per 100 studs. Hero props 15-40 studs; small props >= 4 studs (anything smaller vanishes at flight height - V8_7 cupcakes).
| # | Ours (V8) | TAE ref | Lacks | Floor base / wall-top | Recipe (props, sizes vs avatar) |
|---|---|---|---|---|---|
| 1 Farm | V8_2: good pines + barn; tape line; checker visible | MAP2_16, 17, 22, 26 | border band, giant pines, shoulder islands | #B9DC5C / #8CC85A | Pines: mix 3 sizes - 14 (3 av), 20 and **28 tall (6 av) with 10-12 tiers** (MAP2_17) at 1 per 15 studs each wall foot; purple rock stacks 6-8 wide. Hero: barn + windmill on the outer shoulder every 400. |
| 2 Forest | V8_3: pines + red mushrooms small | MAP2_16 | darker but still bright floor, denser cluster, bushes | #8FC452 / #6FAE45 | Clusters of 2-3 pines (one 28 tall) every 20; bushes = 3 offset cubes 4/3/2 #6BB43E; logs 10x3x3 #9A5A36; mushrooms 6-8 tall (not 3). Hero: hollow stump 16 wide x 10 tall every 500. |
| 3 Desert | not captured in V8 (unknown) | MAP2_15, 35 (BIKE) | - | #F0B860 / #E39A52 | Pink crystal clusters (3 tilted 2x8x2 + 2x5x2 spikes, #F29AC8), orange stepped mesas 20x12 (3 tiers), cactus 12 tall; on shoulders **stepped pyramids 30 wide** (BIKE MAP2_35 shows terraced sandstone cliffs as the wall itself - option for the outer terraces: 3 sandstone tiers #E8B872/#D9A060). |
| 4 Frozen | not captured in V8 | MAP2_02, 13, 14, 37 (BIKE ice cliffs) | - | #F1F5F8 / #E2ECF4 | Frosted trees (pine recipe with tiers #DDE9F5 / #B8D4EE + pale pink #F4CFE0 variants), snowmen 3 cubes 4/3/2, ice blocks 6-8 cubes #CFEFF8 Transparency 0.2; outer terraces pale blue ice tiers (BIKE). |
| 5 Dino | V8_4: lime floor, flat-top acacias, flat rock slabs; yellow tape line; grey pyramid far | MAP2_07, 21 (Volcano), BIKE lava | floor reads like Farm (same lime!); props flat and small | **#B98F55** warm brown-olive (not lime) / #7A9A45 | Dead black trees (trunk 2x14 + 3 angled branches 1.5x8, #3A3436) mixed with ferns; **brown stepped rock mounds** 20 wide x 8 (3 tiers #8A5A44/#6E4636) (MAP2_21); volcano cone on a shoulder every 600; **hot-air balloons** (sphere-ish 3-tier voxel 10 wide + basket, red/yellow) 60-90 studs above the lane, 1 per 300 (MAP2_07). End border = lava flagstone. |
| 6 Lagoon | V8_5: teal checker floor, sand wall tops, tiny palms, striped pool | MAP2_12 (Underwater), Beach TAEMAP_23 | floor too close to Jungle, props tiny | **#F3E8B8 cream sand** / #F7EFC8 | Palms 18-22 tall (trunk 6 offset 2x3x2 blocks leaning, 4 leaf slabs 10x1x3), orange/purple coral trees 10-14 (MAP2_12, branching 2x2 sticks #F08A4A), kelp zig-zags 12-16 #4DBB6A; a light-cyan 6-wide curb strip along each wall foot (TAE Beach). |
| 7 Jungle | V8_6: same teal floor, small palms, grey cubes, temple far | MAP2_09 (Sakura), 11 (Mushroom) | needs its own hue + giant verticals | **#5FBF4A deep green** / #4FA83E | Giant bamboo clumps (3-5 stalks 2x20-28x2, #8CC45A with 0.5 dark rings every 4), red torii pairs as heroes every 250 (legs 2x16x2 #C9443C, 2 black beams 24x2x2 #2E2E34) spanning a wall-foot path, giant red-cap mushrooms 10-14 (MAP2_11), stepped temple 30 wide on a shoulder every 500 (keep). |
| 8 Candy | V8_7: pink checker floor good, white wall tops with notches, lollipops + cupcakes 3-5 studs | MAP2_10 (Candyland), TAEVIS_38/40 | scale: everything 3-4x too small; chocolate band flat | #F4A9D2 / #FBD3EA | Cupcakes 12-16 tall (base 10 wide #F3D08A, frosting tiers #F7A6CF, cherry 3), lollipops 18 tall (stick 1x14x1 white, disc 8x8x2 red/white rings), **giant tilted waffle cone** 8x24 (MAP2_10), chocolate bars 12x2x6 #6E3B26 leaned on the walls; border into it = lilac flagstone, not chocolate. |

### 1.8 Walls per zone (wall face colour)
TAE keeps the **same red inner face in every zone** (V MAP2_07-16). Ours too (V8_2-7). Keep. Only the cap/shoulder/islands recolour per zone (table above, "wall-top" column).

### 1.9 Sky / horizon
- **Ref:** MAP2_01/03/04 (strip floats; under/around it a pale sky-blue void; big cartoon clouds), MAP2_07 (balloons in the sky add depth).
- **Ours:** cyan void + the outer grass plain cuts the horizon in a straight line at wall-top height (V8_2-8).
- **Recipe:** geometry only (owner owns Lighting/Sky): remove the infinite outer plain so the horizon below the clouds is void; fill the mid-distance with the floating islands (1.5) and 1 balloon per 300 studs (zone 5+), 1 ringed planet per 400 studs in a late zone (planet = 3-tier voxel sphere 24 wide #A35FC9 + flat ring 40 wide x 1 #F2C38A, tilted 20 deg, on a shoulder - MAP2_05).

### 1.10 Beyond-the-walls scenery
- **Ref:** MAP2_01 (islands), MAP2_05 (planets, purple blobs, beach visible at the far end), MAP2_34-37 (BIKE: terraced canyon strata, cliffs at different heights, next zone's cliffs + gate visible at the end of each zone).
- **Ours:** nothing but the flat plain + occasional barn/pyramid.
- **Recipe:** per zone, outer scenery = shoulder (props) + 3-5 islands per 250 per side + 1 hero on a shoulder per 400-600 (barn, stump, pyramid, igloo, volcano, lighthouse, temple, giant cake). Keep total <= ~150 parts per 250-stud section (islands are 2-4 parts each).

---
## 2. THE 12 BIGGEST MAP GAPS (ranked by what a player sees first)
| # | Gap | Fix recipe (short) | Frames |
|---|---|---|---|
| 1 | Flat grass plain to the horizon beside the lane | Wall top 8 wide; outer shoulder 12 lower, 40 wide; 3-5 floating stepped islands per 250 per side; void beyond | MAP2_01, 03 |
| 2 | Borders = tape lines / striped pool | 20-deep flagstone band, full width incl. under walls + shoulders, own Voronoi texture, colour per pair (1.6) | MAP2_01, 08, 13, 19 |
| 3 | Late-zone props 3-4x too small | Heroes 15-40 studs, small props >= 4; sizes in 1.7 | MAP2_07, 09, 10, 12 |
| 4 | Lagoon and Jungle share a teal floor; Dino floor = Farm lime | Lagoon cream #F3E8B8, Jungle green #5FBF4A, Dino warm brown #B98F55 | MAP2_07-16 sequence |
| 5 | Prop density drops after zone 2 | Rhythm: 1 per 15-20 per wall foot, hero every 60-80, middle cluster per 60, shoulders 3-4 per 100 | MAP2_09, 15, 16 |
| 6 | Wall low for the lane (7:1) | Inner face 34-36 high, strata band + lighter lip | MAP2_01, 27 |
| 7 | No sky depth props | Hot-air balloons (zone 5+), ringed planets on shoulders (late zones) | MAP2_05, 07 |
| 8 | Pines one size | 3 sizes up to 28 tall with 10-12 tiers, clusters of 2-3 | MAP2_16, 17 |
| 9 | Rocks = flat slabs | Lumpy stepped blob mounds 8-20 wide (purple in Farm, brown in Dino) | MAP2_06, 21 |
| 10 | Launch text thin/small | Letters 14-16 tall, word 110 long, black outline 1.2, + "SAFE ZONE" at the gate facing the lane | MAP2_18, 40 |
| 11 | Hub walls bare outside, stalls far from pens | Terraced hub wall tops with pines every 15; stall row 20-30 behind the pen gates; hero statue plinth by the lane | MAP2_24, 32, 33 |
| 12 | Zone signs on posts in the lane (V8_5/7) + mid-zone tape | TAE has none (zone bar only, UPD2 too). Keep the "Need N Thrust" info but move it to the HUD zone bar / a floor decal at the border; delete tape lines | MAP2_22, V8_5 |

## 3. Could not find (owner in-game photos would settle it)
1. A true top-down of the TAE hub (pens + stalls + arch in one shot) and the pen row seen **from directly behind** (back wall side).
2. Hacker and Prehistoric zones + the lane end in UPD 2 (no footage reached > 2,400 m this round).
3. The wall from the side at ground level (exact face height vs avatar; E 20 from overhead).
4. Whether the outer islands follow the whole strip or only early zones (seen at 129 m and 540 m only).
5. Our own V8 Desert (z3) and Frozen (z4) - no V8 screenshot exists; capture them before building.
Owner: 5 screenshots in TAE - hub from the arch top, behind the pens, wall side-on with your avatar touching it, 2,800 m+, end of lane.

## Honesty
VERIFIED: player counts (API), every frame claim (file named), zone order in UPD 2 (U6 zone bar). ESTIMATE: all sizes (from 720p video vs avatar/stud tiles), all hex values (chosen for our lighting, must be capture-checked +-10 %). The flagstone texture must be our own (generated), never theirs.
