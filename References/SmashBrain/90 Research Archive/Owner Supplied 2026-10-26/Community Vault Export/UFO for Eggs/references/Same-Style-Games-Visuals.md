> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
updated: 2026-10-16
tags: [ufo-for-eggs, reference, look, visual-study]
---
# Same-style games - how they look (visual study 2, 2026-10-16)
Owner: "analyze many different games in the same style ... our game looks pretty ugly"; wants checker on all surfaces + better models around the map.
Method: Roblox explore-api sorts + games API (numbers below VERIFIED from the API at 2026-10-16 ~19:00), 2 YouTube videos per game (yt-dlp, 480p, first 10 min, scratchpad only), ffmpeg 5x5 contact sheets (1 frame / 24 s) + targeted frames + zoom crops. Nothing was run from the downloads.
Labels: **V** = seen in a frame (file named), **E** = estimate (sizes/hex read by eye from compressed video; video grading makes colours look more neon than the place).
Frames: `Reference Images\UFO for Eggs\video\STYLE_<game>_NN_*.jpg` (38 files). Older sets: SAEV_*, TAEV_*, TAEMAP_*, PROG_*.

## Games studied (VERIFIED from games.roblox.com, 2026-10-16)
| Tag | Game | Place id | CCU | Visits | Videos used |
|---|---|---|---|---|---|
| SAE | Steal An Egg | 107778070777162 | 1,407,905 (#1 Top Playing Now) | 8.34 B | BZIVE-9uc-w, 0sqILTHsdU8 |
| BSE | Break and Steal an Egg | 114326934417838 | 195,672 (#1 Top Trending) | 143 M | MtNnuhxs5jk, wl-0xxS9fBo |
| SAB | Steal a Brainrot | 109983668079237 | 103,174 | 74.0 B | O-6kh7Pq_n0, YBVrsuMSqLk |
| CLIMB | Climb For Animals Eggs | 85738654635245 | 48,546 (Up-and-coming) | 17.1 M | bqbbELKHyBY, zVqACy0h8Ao |
| SFE | Shoot For Eggs | 135911818477576 | 6,141 | 8.66 M | 1BWMk2WYfms, M8NO6IwjLbg |
| CTSE | Clone to Steal Eggs | 76943966208523 | 4,107 | 13.8 M | 6TfOr2n_pwg, EwLUhP_2eQo |
| OSA | Open Sea For Animals! | 88047783411976 | 2,713 | 14.9 M | tM7EwwHLyAw, 9JXl5kFDKMA |
| KEYB | +1 Speed Keyboard Escape | 95082159892680 | 56,201 | 6.47 B | I12L26L6-Mo, rMTeL8HME9w |
| (RIDE) | Ride A Pet | 124216119978534 | 62,724 | 395 M | onqwczoSiVo, TTuZ0YvWeU8 - contrast only: smooth non-stud style, not our style |
Also seen in the sorts but not studied: Steal A Pet 134655615213640 (1,016 CCU), Train Pets for Eggs 100655715596680 (714 CCU, closest name to ours, tiny).

## Per-game look profiles
### SAE - Steal An Egg (the #1)
- **Palette:** lime grass floor (flat, one colour in the base) V `STYLE_SAE_07_ZOOM`; terracotta/salmon corridor walls; brown 2-rail wood fence; dark navy signs; zones re-tint the lane floor (sand yellow Prehistoric, green Jungle, white Snow, blue Lake/Abyss, dark Volcano/Space) V `STYLE_SAE_04/05`.
- **Checker/studs:** 1-stud studs on every floor (fine, low relief) V zoom. Base floor reads as flat lime, almost no checker; **lane zones use a 2-tone checker ~8 studs E with only ~8-10 % value difference** V `STYLE_SAE_04` (Jungle), `_05` (Prehistoric sand).
- **Props:** big ribs/bones arches + dead trees in Prehistoric, voxel trees on wall tops, a big "?" display box, striped market stalls (Trails). Props hug the walls; lane centre stays open.
- **Plot:** fence rectangle on the same floor, dark sign "Unlock: $1K" on the fence, one giant voxel egg in the middle V `STYLE_SAE_01`. Upgraded pens get a blue/white fence V `STYLE_SAE_06`.
- **Training (Speed only):** each plot has a personal treadmill next to a **blue arcade machine** (screen with "?", red heart lights, red button) V `STYLE_SAE_02/08`. The treadmill **changes colour/model per tier** (grey -> cyan -> yellow/gold) V `_02/_03`; dark sign "Upgrade Level 5 > Level 6 $3B" in front; "+N/step" counter over it; on-screen "Use your treadmill to become faster" + shoe-icon speed number.

### BSE - Break and Steal an Egg (#1 trending)
- **Palette:** same lime base + terracotta/salmon walls as SAE; zones strongly themed: desert sand-yellow floor + sandstone pyramids + cactus V `STYLE_BSE_01`, ocean = royal-blue stud floor with coral and blue walls V `_04`, snow white, candy pink with lollipops, lava orange.
- **Checker/studs:** 1-stud studs everywhere, no visible checker on the lane; desert floor has stud texture with darker sand border strips.
- **Props:** dense themed clusters along both walls every ~15-25 studs E (cactus, dead trees, rocks, crates, coral, giant lollipops). Voxel blocky models, no outlines.
- **Plot:** brown fence, later white/blue fence V `_03`; dark navy "Upgrade Pen Lv.4 > Lv.5 $1.7B" sign; white rarity/cash billboards on pets.
- **Guides:** big white chevron arrows painted/floating on the floor pointing to the next objective V `_02`, `_07`; huge white down-arrow over the objective; red SAFE line.
- **Training:** Speed = **stone-brick treadmill** (grey brick frame, black belt, glowing neon end) on the plot with a dark "Upgrade Treadmill Lv.1 > Lv.2 $850K" board V `_05`; "+1" + shoe icon pops. Power = pickaxe tiers from a Pickaxe Shop stall (visual is the tool); eggs have an HP bar you break V `_06`.

### SAB - Steal a Brainrot
- **Palette:** saturated pure green grass, red carpet road down the middle, grey/black sci-fi base buildings with neon trim V `STYLE_SAB_01/02`. Less "toy", more city.
- **Plot:** a 2-storey base building per player with name sign, bright green pad tiles inside for each brainrot, laser door ("Lock Base"). No training.
- **Takeaway:** the plot is an object with a **front facade + owner name**, not just a fence.

### CLIMB - Climb For Animals Eggs
- **Palette:** two greens checker floor, orange/brick stud walls, red/orange wood fences, striped stall canopies (blue/white, red/white, purple/white).
- **Checker:** **every floor tile is a raised square with an inset border, ~4 studs E, alternating two close greens** V `STYLE_CLIMB_07_ZOOM`, `_01`. This is the closest to the owner's "checkered on all surfaces" ask and it still reads calm because contrast is low.
- **Props:** wooden shelves/crates/ladders leaned on the walls, wall-top trees, mushrooms, big dragons on display.
- **Plot:** orange 2-rail fence rectangle, tutorial red arrow trail into it V `_01`.
- **Training (2 stats, 2 looks):** Stamina = climbing height, bought at a **Stamina Shop stall** (popup "+4 Stamina 44 > 48", progress "4 upgrades to reach Crystal Mines") and the climbing walls themselves are giant coloured stud towers per zone (pink crystal, gold, ice, white) with a side STAMINA bar V `_04`. Speed = **themed treadmills**: candy treadmill (pink belt, donuts/cupcakes/lollipops on the frame) V `_02/_06`, ice treadmill, each with a red STOP button.

### SFE - Shoot For Eggs
- **Palette:** Halloween event: **orange 2-tone checker floor (~4 studs E)**, dark-red/brick walls, autumn orange voxel trees, jack-o-lanterns, cyan sky with a voxel city skyline V `STYLE_SFE_01/03`.
- **Props:** red/white bullseye target stands, spin wheel, striped Sell stall, giant mushroom and strawberry pet models, lamp posts, a road strip with houses beside the plots.
- **Plot:** low wood fence, dark sign "Upgrade plot 2/10 pets Level 1 > Level 2 $25K" with a green price button V `_01`.
- **Training:** damage = gun tiers (Gun Shop window), practice by shooting targets; no machine.

### CTSE - Clone to Steal Eggs
- **Palette:** lime stud floor, voxel trees + red mushrooms, purple portal, grey gravestone; Jurassic zone = darker green with volcano and dino skeleton V `STYLE_CTSE_03`.
- **Plot:** fence + a yellow "Upgrades $10K" floor tile + gravestone (clone spawner) V `_02`.
- **Training:** Speed treadmill; default is a **plain grey metal treadmill** V `_04`; while running it bursts **purple/white glow particles** with light-blue "+3 Speed" shoe pops V `_01`. A Treadmill Shop sells skinned treadmills (Dojo, Void, Hacked, Balcony, Ultra) - each a full theme (colours + props on the frame).

### OSA - Open Sea For Animals
- **Palette:** lime stud base, sand lane, giant **translucent ice-blue tsunami walls** either side of the lane V `STYLE_OSA_04`, red fences, white "SAFE ZONE" 3-D floor letters with cyan shields V `_03`.
- **Guides:** a line of green chevrons on the sand pointing down the lane V `_05`.
- **Training (Strength):** a **round lilac pad with a thick purple neon rim**; standing on it you lift a barbell overhead; the weights are big voxel spheres that change per tier (dumbbell sphere -> strawberry -> spike -> gold -> diamond, from a Weights Shop) V `_01/_02/_06`; "+4 Power" with a gold-bicep icon pops, white light rays, red STOP TRAIN button. Speed is a plain Upgrades window (no machine) - so Strength gets the showy object.

### KEYB - +1 Speed Keyboard Escape
- **Floor is the trainer:** the whole lane is giant keyboard keys (pink/white, chocolate brown) that you walk on; every step adds speed V `STYLE_KEYB_01`. Neon orange beams overhead, Halloween pumpkins. Shows how far a single strong surface motif carries a whole game.

## CROSS-GAME CONVENTIONS (what all the polished ones do)
1. **Studs everywhere, checker optional and quiet.** Every surface has 1-stud studs (V all). Where a checker is used it is 2 tones of the SAME hue with ~8-12 % value difference (E), tile 4-8 studs (E), and on CLIMB each tile is a bevelled square. Never high-contrast chessboard. Walls: solid colour + studs (SAE/BSE/TAE) or large squares.
2. **One dominant hue per surface, per zone.** Floor = one hue, walls = one warm hue (terracotta/salmon/brick), fence = brown, signs = dark navy. Zone change = floor + wall + props all re-tinted together.
3. **No outlines.** No SelectionBox/black edges on any game (V). Shape reads from blocky voxel silhouettes, stepped shading and bright Neon accents.
4. **Prop density:** themed clusters along both walls / wall tops roughly every 15-25 studs (E), 2-4 prop types per zone (tree + rock + one zone hero like cactus/bones/coral/lollipop) and one **hero landmark per zone** (pyramid, rib arch, volcano, giant mushroom). Lane centre stays clear.
5. **Plots = fence + sign + one hero object.** Low 2-rail wooden fence on the shared floor, dark navy upgrade board with white "Lv.X > Lv.Y" + green price pill at the entrance, a giant egg / "?" box / treadmill inside; fence colour upgrades with tier (brown -> white/blue). SAB/CTSE add an owner name + facade.
6. **Signage:** dark navy boards, white bold text (Fredoka/Gotham-Black style), green buy pill, red STOP/Drop pill; pet billboards: name (white), rarity (rarity colour), $/s (green).
7. **Guidance:** white floor chevrons, a big floating white down-arrow at the objective, a red tutorial arrow trail, red SAFE line + 3-D "SAFE ZONE" floor letters.
8. **Market stalls with striped canopies** for every shop (Trails, Pickaxe, Stamina, Sell) - a cheap prop that fills space and doubles as UI.
9. **Glow + particles = feedback only:** training emits sparkles/light rays + floating "+N <stat>" text with the stat icon; rarity auras on pets; rainbow trail behind the runner; Neon only on machine accents, rims and treadmill ends.
10. **Sky:** bright cartoon-cloud skybox, cyan; dark/space only for late or special zones.
11. **Every stat gets its own object + icon + colour** (see next section).

## Stat-training designs seen (how each stat looks/feels different)
| Game | Stat | Object | Colour / FX | Feedback |
|---|---|---|---|---|
| SAE | Speed | treadmill + blue arcade machine on your plot, tier = new colour/model | grey/cyan/gold belt, white sparkles | "+N/step", shoe icon |
| BSE | Speed | stone-brick treadmill on plot | grey brick + neon end | "+1" shoe pops, upgrade board |
| BSE | Power | pickaxe tiers (tool), egg HP bar | tool colour per rarity | damage numbers |
| CTSE | Speed | grey metal treadmill, shop skins (Dojo/Void/Hacked) | purple glow burst | light-blue "+3 Speed" shoe |
| CLIMB | Stamina | stall upgrade + zone climb towers | tower colour per zone | stamina bar, "X upgrades to reach <zone>" |
| CLIMB | Speed | themed treadmills (candy, ice) | prop-covered frames | STOP button, shoe pops |
| OSA | Strength | round pad + overhead barbell, weight tiers | lilac pad, purple neon rim, light rays | "+4 Power", gold bicep |
| SFE | Damage | guns + bullseye targets | red/white targets | damage + cash pops |
| KEYB | Speed | the floor (keyboard keys) | pink/chocolate keys | "+N Speed" per step |
Pattern: **different silhouette (belt vs pad vs tower), different icon (shoe vs bicep vs bolt), different pop colour**, and the tier visibly changes the object (colour, skin or weight model). Our V7 Thrust and Speed trainers are the same frame in two colours - the one thing every reference avoids.

## Ours vs them (V6_*, V7_*)
- Our lime is flatter and more neon than SAE's (owner Saturation 0.7 boosts it); the checker overlay is invisible at play distance in V6_hub.
- Terracotta walls are the biggest thing on screen and are empty (no shelves, crates, trees on top except a few), V7_1 / V7_3.
- Props: a handful of cone trees and purple blocks; no zone hero landmark; no stalls.
- Trainers look like small goal frames; signs are fine (navy + price pill already match).

## TOP 15 TO ADOPT (ranked, concrete recipes)
1. **Two trainers, two silhouettes.** Speed = treadmill (black belt, grey frame, neon cyan end strip, small control panel with 3 red lights). Thrust = **rocket test stand**: round 10-stud pad with an orange Neon rim, a voxel booster/engine on a gantry above it that fires a flame + smoke ParticleEmitter while training. Pops: Speed "+N Speed" light-blue with shoe icon; Thrust "+N Thrust" orange with rocket icon. (OSA pad + SAE treadmill)
2. **Tiered trainer skins.** Each upgrade level swaps colour/model: grey -> cyan -> gold -> rainbow (treadmill belt + frame; test-stand engine + rim). Upgrade board stays in front ("Lv.1 > Lv.2" + green price). (SAE/CTSE)
3. **Quiet checker on every floor.** Two tones of the same hue, value diff ~10 % (e.g. lime #7FD83A / #74C935 before Saturation 0.7, E), 4-stud tiles with a 0.2-stud darker inset border (CLIMB), studs texture on top. Hub/plots use it; lane zones re-tint it per zone (SAE Jungle/Prehistoric).
4. **Walls: break the wall face.** Keep terracotta + studs, add a 1-stud lighter lip on top, wall-top voxel trees every ~20 studs, and against the wall: wooden shelves, crate stacks, barrels, ladders (CLIMB) every ~25 studs. Large 8-stud wall squares at ~8 % contrast if checker is wanted there.
5. **Zone hero landmark + 3 zone props.** Pip Pasture: giant hay bales + windmill; Mossy Hollow: huge mushrooms + logs; Sunny Dunes: pyramid + cactus + bones; Frosty Peaks: ice spikes + snowmen; Stomp Valley: rib arches + volcano. Clusters every 15-25 studs along both walls, centre clear. (BSE/SAE)
6. **Striped market stalls** for every shop/upgrade NPC (canopy stripes white + one colour per shop, board on top). Put 3-4 along the hub edge. (all)
7. **Plot = fence + navy sign + hero object + name.** Brown 2-rail fence, navy upgrade board at the gate, owner name sign, the trainer pair inside; fence turns white/blue at max tier.
8. **Floor guides.** White chevrons on the floor from spawn to the trainers and from plot to the UFO; floating white down-arrow over the current objective; keep the red SAFE line + add 3-D "SAFE ZONE" floor letters with shields (OSA/TAE).
9. **Training FX:** while training, light rays + sparkle burst every rep, stat-coloured +N text rising from the player, short bounce on the object. Stop button red pill under the player.
10. **Pet billboards** the reference way: name white, rarity in rarity colour, "$X/s" green, all with black stroke; small aura particle for Rare+.
11. **No outlines; Neon only on accents** (trainer rims, belt ends, portal edges). Everything else Plastic + Studs.
12. **Lane edge dressing:** a 2-4 stud darker floor border strip along each wall base (BSE desert) so floor and wall don't meet in one flat seam.
13. **Rainbow/colour trail behind the player** on movement (cosmetic) - every reference shows one in nearly every lane frame.
14. **Backdrop beyond the walls:** distant voxel hills/city skyline/ice walls so the sky line isn't just wall top + sky (SFE city, OSA ice, TAE terraces).
15. **Per-zone sky/fog tint only through props/surfaces** (owner owns Lighting): darker wall colours + glowing props in late zones instead of Lighting changes.

## Honesty
VERIFIED: all CCU/visit numbers (API), every "V" frame claim (file named). ESTIMATE: every stud size, distance and hex value (compressed 480p video, colour-graded by YouTubers). Not checked: lighting settings of any reference place (can't read them), exact part counts.
