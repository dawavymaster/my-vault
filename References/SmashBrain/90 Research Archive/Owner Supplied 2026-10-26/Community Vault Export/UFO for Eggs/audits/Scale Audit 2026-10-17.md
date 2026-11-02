> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
date: 2026-10-17
tags: [ufo-for-eggs, audit, scale, sizes]
---
# Scale Audit 2026-10-17 (read-only, scale auditor seat)

Owner: "make sure everything is a good size and doesn't look too small or too big."
Ruler: Roblox avatar = 5 studs (R15 ~5.2). Reference frames = 1280x720 YouTube captures; the Roblox top bar in them is ~39 px, i.e. they are 1080p PC frames shrunk x0.667, so **1080p px = frame px x 1.5**. Our screenshots are 1186x642 / 1578x642 Studio captures (x1.68 / x1.68 to 1080p).
Labels: VERIFIED = measured in a frame / read in code. EST = judged by eye vs the avatar (+-30 %). Code values are VERIFIED (file:line).

## Table (ranked by how much a player notices)
| # | Item | Reference size (source) | Ours (file:line) | Verdict | Exact new size |
|---|---|---|---|---|---|
| 1 | **Guardians zones 1-5** vs zones 6-8 and vs the UFO | TAE chaser = a wave that fills the screen (TAECHASE_19-23); "giant" creature must out-size the 16-stud UFO | Honkzilla kit 0.8 = ~6-7 tall (`UfoModelBuilder.luau:162`), Grumblehoot 0.9 (:194), Sandswoop 1.15 (:229), Blizzbeak 1.65 (:268), Screech 1.4 (:304) = **6-13 studs**; zones 6-8 = 24-34 (`UfoConfig.luau:470-480`). Models_Guardians vs _6_8: zone 5 guardian is 1/3 of zone 6's. Honkzilla CatchRadius 16 (`UfoConfig.luau:448`) is bigger than the goose | **too small** (VERIFIED code + Models_*) | Scale each to a target body height (keep wings proportional): Honkzilla **18**, Grumblehoot **19**, Sandswoop **20** (wingspan ~36), Blizzbeak **21**, Screechasaurus **22** (wingspan ~44); 6-8 stay 24-34. Kit factors ~ Honk 0.8->2.4, Grumble 0.9->2.3, Sand 1.15->2.4, Blizz 1.65->2.6, Screech 1.4->2.3 (re-measure bbox after; ScaleTo to the target height is safer than guessing) |
| 2 | **Egg during extraction count-up** (beam / grab) | TAECHASE_07-09: the egg fills **~45 % of screen height** at the count-up | camera `distC = 46 + 14*(scaled-1)` (`UfoRun.luau:953`), FOV 70; V7_8: egg in bubble ~60 px of 642 = **9 %** | **too small** (VERIFIED) | `distC = 22 + 8*max(0, scaled-1)`, height `10 + 3*(scaled-1)`, FOV 70 -> **60** during the count-up -> egg ~25-30 % of the screen (do not copy TAE's 37x screen-fill bug) |
| 3 | **Guardian shot** (3 s reveal) | TAE wave close + big (TAECHASE_20/21) | camera `hover + (6, 8, 24)` (`UfoRun.luau:959`), FOV 62 (:961), guardian at BACK 90 (`UfoConfig.luau:1028`): a 7-stud goose at ~110 studs = ~6 % of screen height | **too small** | After fix #1: FOV 62 -> **40** for the shot (zoom, no gameplay change) -> guardian ~25 % of screen height |
| 4 | **Zone progress bar** (runs) | TAEUI_18 / TAECHASE_12: x 19-81 %, **height 7 % of screen** (~52 px at 720 = 78 px at 1080p) | `barH = 34*k` (`UfoRun.luau:489`) = 37 px at 1080p (3.5 %), 20 px on iPhone 14; segment text ~10 px (V7_8) | **too small** | `barH = 64*k` (70 px at 1080p, 38 px phone); marker `mk` 34 -> 56; segment labels TextSize >= 0.45 x barH |
| 5 | **Lane walls vs lane width** | TAE lane inner ~60-70, wall face ~20 = ratio ~3:1 (Map note, TAEMAP_05, TAEVIS_03) | lane inner 160 (`UfoConfig.luau:329` CORRIDOR_HALF_WIDTH 80), wall 22 (`:336`) = ratio 7:1; V8_2: walls read as low curbs from the flight cam | **walls too low for our width** (lane must stay wide for 6 pads + UFO steering) | New `STRIP_WALL_HEIGHT = 34` for the strip walls only (hub walls keep 22); arch pillars ride on the wall tops automatically. Wall-foot pines in the lane: scale 1.0 -> **1.3** so they keep ~0.75 of wall height |
| 6 | **Window close X + window buttons on phones** | Roblox tap target >= 44 px (owner rule) | X 44 design px (`UfoUI.luau:1009`), window buttons 44 high (`UfoHud.luau:458`), On/Off 52 (`UfoHud.luau:672`); phone window scale = 0.6 x 1.25 = **0.75** (`UfoUI.luau:1177`) -> X 33 px, buttons 33-39 px | **too small on phones** | X **60** design (45 px phone), all in-window buttons min height **60** (Claim/Buy/On-Off) |
| 7 | **Launch pads vs UFO** | (no TAE pad; OSA round pad ~10 dia under a 5-stud avatar) - the pad must read as "UFO parks here" | pad 10 x 10 + rim 10.5 (`UfoWorldBuilder.luau:489`), UFO tier 1 = 16 dia, tier 6 = 21.6 (`UfoModelBuilder.luau:473`, :547) -> UFO hangs 3-6 studs over the pad (V7_2) | **too small** | Pad **16 x 0.24 x 16**, rim **16.6** (LANE_SPACING 22 still leaves a 6-stud gap) |
| 8 | **Animals (all)** | TAEVIS_06: Common chicken ~1.3-1.5 avatars (~7 studs); TAEVIS_13: Legendary capybara ~0.8 avatar long, unicorn ~1 avatar; config note says target ~5.5 | Wobblechick 4.4 tall at zone/rarity x1 (`UfoModelBuilder.luau:620`, A_ZONE/A_RARITY :585-586); V7_6: chick ~0.8 avatar | **slightly small** | Global x**1.25** on `s` in `buildAnimal` (:1492): Farm Common ~5.5, Dino Secret ~11, Candy Secret ~12. Keep the zone/rarity ladders |
| 9 | **Leaderboard slabs** | TAE slab ~10 wide x ~16 tall (Bible 2, TAEMAP_25 ~3 avatars) | 18 x 23.6 slab + 3 caps = **~31 tall** (`UfoWorldBuilder.luau:1250`, recipe x1.8); V8_11: towers over the 8-tall Sell stall next to it | **too big** | Recipe x**1.3**: slab **13 x 18 x 2.5**, caps 10.4 / 7.8 / 5.2 x 1.3, plinth 15 x 1.2 x 5 -> ~23 tall. Keep PixelsPerStud 20 (text stays crisp) |
| 10 | **Showcase plinth** | TAEVIS_31: King Shark red plinth ~3.5 avatars = **~17 wide**, ~1.5-2 tall | plinth 12 x 3 x 12 (`UfoWorldBuilder.luau:562`) under a 21.6-wide Tier 6 UFO + ~10-tall Rex (V8_13: UFO overhangs, sign squeezed) | **too small** | Plinth **18 x 2 x 18**, trim 18.6, sign 12 x 4 -> **16 x 4** (:583); UFO lift stays Rex height + 2 |
| 11 | **Carried egg label** | TAECHASE_12: "Mythic Egg" ~45 px at 720 = ~68 px at 1080p | CarryTag 240 x 56 px, first line 30 px (`UfoRunServer.luau:436`, :444) | **too small** | **330 x 84** px, lines 44 + 34 px |
| 12 | **Left HUD tiles** (Shop/Index/Rebirth/Gift) | TAEVIS_01: tile ~85 px at 720 = **128 px** at 1080p | LT 104 x HudScale 1.1 = 114 px (`UfoHud.luau:84`) | **slightly small** | LT **116** (128 px at 1080p; 65 px iPhone 14) |
| 13 | UFO tier sizes | none (our own) | Scale 1 / 1.03 / 1.07 / 1.12 / 1.18 / 1.35 (`UfoModelBuilder.luau:506-547`): tiers 1-3 look the same size | too samey | 1.0 / 1.08 / 1.16 / 1.25 / 1.35 / 1.5 (pad 16 still fits tier 1; tier 6 = 24 dia) |
| 14 | Pen tags (animal) | TAEVIS_13: name ~35 px at 720 at avatar depth = ~5.5 studs wide tag | TAG_W 6 x TAG_H 3.2 studs (`UfoConfig.luau:992`) | ok (the 3.6 x 1.9 in V7_6 is the old value) | - |
| 15 | Egg tags / growing egg / nest | TAEVIS_06: egg ~3.5-4 tall on a ~4 disc, "Egg / 2s" 2 lines ~1.5 studs | egg 3 x 4.2 (`UfoModelBuilder.luau:1548`), nest x1.3, HatchSpot 6; EGG_TAG 3.4 x 1.2 (`UfoConfig.luau:753`) | ok | - |
| 16 | Carried egg overhead | TAE size-scaled; SAE small | 4 studs max extent (`UfoConfig.luau:1000`), V7_4 ~0.6 avatar | ok | - |
| 17 | Pen cells / fence / boards | SAE cell ~24, fence ~3.5-4; TAE board ~6 x 4 | CELL 24, fence 4 (`UfoWorldBuilder.luau:209`), unlock board 7.4 x 4.8 | ok | - |
| 18 | Sell stall | TAE ~12 x 10 base, ~8 tall | 14 x 12 mat, ~12.6 with sign (`UfoWorldBuilder.luau:1216`) | ok (looks small only next to the 31-tall boards -> fixed by #9) | - |
| 19 | Pines / rocks | TAE pine 10-16, rock 4-7 x 2-4 | pine ~18.5 at s1 (`UfoWorldBuilder.luau:282`), rock 7 x 5.75 | ok in the hub; lane see #5 | - |
| 20 | Arch | board spans lane +20 | board 70 x 14 over a 160 lane, pillars 8 x 24 on wall tops | ok (rises with #5) | - |
| 21 | Floor text | TAE "Safe Zone" ~50 long, 6-8 tall letters | LAUNCH ZONE 124 x 16, SAFE ZONE 100 x 13 | ok for our 160 lane (V8_1 garble = viewing angle, not size) | - |
| 22 | Zone-border water | TAE flush strip ~10-12 deep | 12 deep border, 6-deep streams | ok | - |
| 23 | Flight / chase cams | TAE run cam = default follow, chaser off screen | flight (0, 9, 26) FOV 70-92 (`UfoConfig.luau:1001`), chase (0, 10, 28) (`UfoEscape.luau:396`): UFO ~18 % of screen width | ok | - |
| 24 | Main button / money rows / right tiles at 1080p | Throw 308 x 113, stat rows ~57 px, right tiles ~93 px | 396 x 92, rows 51 px, right 97 px | ok | - |

## Could NOT measure (and the owner photo that settles it)
No frame has a TAE avatar next to: a leaderboard, a stall, the arch, a wall face, a growing egg at a known distance, or a pet of each rarity. Our V8 shots have no avatar at all.
Owner photos from inside Throw an Egg (PC, 1080p, **camera side-on, zoomed so the avatar is ~200 px tall**, avatar standing right next to the object):
1. Avatar against a **lane wall face** (inner side, Plains) - wall height + stud tile size.
2. Avatar beside a **leaderboard slab** (front on, whole slab in shot).
3. Avatar beside a **stall** (Weights or Speed), side-on.
4. Avatar at the **arch pillar** foot, camera far enough to see the pillar top.
5. Avatar beside the **King Shark / Qilin plinth**.
6. Avatar in the pen next to **one pet of each rarity** you own (Common, Rare, Epic, Legendary, Mythic) + one **Huge/large-x** pet.
7. Avatar next to a **growing egg** on its disc, and holding a **carried egg** (one 1x, one 10x+).
8. Avatar standing in the **lane centre, camera behind, facing a wall**, so both walls show (lane width in avatars).
9. A **phone** screenshot (any phone, landscape) of the HUD + one open window (Shop or Weights) - tile, X and button sizes on touch.
10. Three frames of the **count-up** at 1x, 5x, 20x+ (egg screen share) and one of the **wave closest** during the reveal.
