> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 0
updated: 2026-10-15
tags: [ufo-for-eggs, reference, look, throw-an-egg]
---
# Throw an Egg (tsunami) - LOOK, PLOT LAYOUT, HOW IT WORKS (build specs)
Game: "[🦈] Throw An Egg!" place 90796158856427 (5-player servers). Owner 2026-10-15: copy BOTH this and Steal An Egg. Full detail (stalls, windows, prices, zone metres, pets) already lives in Throw an Egg 1to1 Reference + Throw an Egg Research - this note is the short build-spec version with the same headings as [[references/Steal-An-Egg-Look|Steal-An-Egg-Look]], plus the COMBINE plan at the end.

**Sources:** frames re-pulled 2026-10-15 at 480p from `f1Zx_o7UOi8` (creptiez), `2j-DaAwy3hc` (Keizinho), `6BCVoVnAsJI` (CurryBlox) - only ~3 videos of this game exist. New frames: `Reference Images\UFO for Eggs\video\TAEV_01..06*.jpg`; older: `Reference Images\UFO for Eggs\TAE *.jpg`, `Reference Images\Throw an Egg\hd\`.
**Legend:** VERIFIED = in a frame; EST = vs 5-stud avatar (+-30%); colours = averaged video pixels (build ~10% less saturated).

---
## 1. Whole map from above
Hub rectangle with a **row of pens at the back**, shops in a strip in front, a **sand "Safe Zone / Throw Zone" band** across the lane mouth, then one long straight lane (13 zones) leaving from the middle of the front wall. Same "line" logic as Steal An Egg, but the hub is wider than the lane.
```
 ===== red block wall ~20 high, grass top, stepped voxel pines, purple rocks =====
 [PEN] [PEN] [PEN] [PEN] [PEN]    5 pens in one row, ~40 x 34 EST each, ~12-15 apart, gates face the lane
  sign+pad+mailbox at each gate; white floor chevrons gate -> throw zone (tutorial)
            open lime studded field ~40 deep EST (spawn in front of own pen)
 boards  NewUpdate  Trails  Weights  Qilin | path | Speed  Sell  FreeRewards  Fuse   (stalls face pens)
 ====== SAND band ~15 deep: "Throw Zone" / "Safe Zone" floor text + red shield ======
 ======== red hub front wall ====|  lane mouth (gate pillars)  |==== red wall ========
                                 | lane ~50-60 wide EST, red walls ~15 high,      |
                                 | 13 zones x ~250 m, water strip at each border  |
```
- Hub ~300 x 110 EST. Plot count 5 (= server size, VERIFIED row, count EST). Walk pen -> throw zone ~10 s at Speed 24 (~60-100 studs EST).

## 2. One plot in detail
(TAEV_01, 02, 04)
- **Pen:** single fenced rectangle ~40 x 34 EST (not a cell grid), gate ~8 wide in the front fence facing the lane. Upgrading the pen raises Level + active slots ("1/5 Active", "+2 EQUIP [$1k]").
- **Floor:** same lime studded floor as the hub, faint large checker: **#ACEB24 light / #9CD420 dark (EST)** - yellower lime than SAE. **2026-10-16 correction: TAE has NO checker (contrast x4 test, see [[references/Throw-an-Egg-Visual-Bible|Visual Bible]] 1.1); the checker is the owner's own rule.**
- **Fence:** dark red-brown wood **#9A4C43**, square posts, 2 rails, X-brace panels by the gate, ~4 high. Event recolours (Gold = yellow).
- **At the gate (outside):** navy "Upgrade Pen / Level 1 > Level 2 / $1k" board on a thick post (left), yellow floor pad "EQUIP BEST ANIMALS!" (further left, ~8 x 5), orange mailbox (right).
- **Inside:** animals roam; eggs on brown discs anywhere, billboard "Egg / timer" or "Ready!" + big red down-arrow, "[E] Hatch"; mystery egg shows an odds table billboard.
- **Above:** big owner + friends headshots over the back fence; your total "$3/s" under your name tag; top banner "You make $25.9k Offline A Day!".

## 3. Materials, colours, lighting, decor, sky
| Item | Colour (EST) | Note |
|---|---|---|
| Floor | #ACEB24 / #9CD420 | studs, faint checker |
| Walls | red #D42A1E (video #D41613-#E20006) | thick blocks, flat **grass tops** with stepped voxel pines (orange trunks), purple stepped rocks, red tower blocks |
| Sand band | #F2D27A EST | "Safe Zone"/"Throw Zone" white letters, black outline |
| Fence / boards | #9A4C43 / navy #37435B | |
| Water strips / tsunami | bright cyan tile texture #3CC8F0 EST | |
| Sky | saturated cyan-blue #4AB8F8 EST, big cartoon clouds | |
- Lighting: flat bright day, saturated. Decor density MEDIUM: trees/rocks on the wall tops and in each lane zone; hub floor itself is clean. Events recolour the whole map (Gold yellow, Toxic grey/green).

## 4. HUD (% of screen, 854x480 frames)
| Element | Position | Look |
|---|---|---|
| Top-left | Roblox buttons + calendar + "UPD 1" | |
| **Zone progress bar** (runs only) | x 19-81%, y 7-14% | 13 coloured labelled segments, avatar head marks progress; "Luck x1.1" under it |
| Left 2x2 grid: Shop (red box), Index (blue book), Rebirth, CLAIM (gift/timer) | x 1-10%, y 35-55% | square tiles ~5%, red "!" badges |
| Slow Mode | x 1-10%, y 58-62% | pill toggle, red dot off / green on |
| Stats | x 1-18%, y 79-98% | 4 lines: blue shoe "Speed: 24", orange arm "Power: 0", green cash "Money: $0", green + "Friend Boost +0%"; heavy rounded font, black stroke |
| Egg / Paw / Spin wheel | x 93-98%, y 34-62% | square tiles stacked |
| Offer (rotating) | x 90-99%, y 2-12% | "X2 SPEED", "STARTER PACK", "PRO PACK" |
| Tutorial line | bottom-centre y 87-91% | white text on dark translucent band ("Go to the throw zone!", "Earn cash: $15 / $15") |
| Throw button / meter | bottom-centre rainbow button; vertical 5-segment meter at right | |
| Hotbar | bottom-centre y 95% | Unequip X + items |
| Event timers | bottom-right | "Gold 6:29" icons |
- Billboards over animals: "Normal / Chicken / Common / +$3/s" (mutation, name, rarity, cash). No loading screen seen (videos start in-game). VERIFIED by absence.

## 5. How it works - first 3 minutes
0:00 spawn at pen, "Go to the throw zone!" + white chevrons -> 0:12 in the sand zone, rainbow Throw button -> timing meter "PERFECT!" -> camera follows the egg ("Watch your egg fly!", distance + "NEW RECORD!") -> egg lands as "Common Egg 0.69x" -> cut to the tsunami ("Escape the Tsunami!", speed tag) -> run back with the egg overhead -> "Equip your egg and click your plot" -> hatch in seconds ("hold E") -> "Earn cash: $15/$15" -> "Walk to the Weights shop and buy your first weight" -> hold weight for Power -> TUTORIAL COMPLETE + Mystery Egg -> throw again farther. Caught = "You are too slow!", back at pen, egg lost.

---
## COMBINE - what UFO for Eggs takes from each
| Area | Take from | Why / how |
|---|---|---|
| Overall map logic (pens at back -> shops strip -> full-width safe line -> one straight strip) | **both agree** | build exactly this order |
| Corridor walls | **Steal An Egg** | tall terracotta 8-stud checker walls with green lip (matches the owner's checker look); no grass-top trees |
| Floors | **Steal An Egg + owner** | lime StudsChecker everywhere (owner's MaterialVariants), alternating darker tiles; plot = fence only |
| Plot shape + growth | **Steal An Egg** | row of 24x24 cells, start 1 cell, navy "Unlock $X" board on the next cell, Upgrade Pen board; 1 row facing the strip |
| Plot extras at the gate | **Throw an Egg** | "EQUIP BEST" pad + headshot/offline banner (both games have headshots) |
| Training machine | **Steal An Egg** | one per plot at the pen front with navy upgrade board + "+N" pops (our thruster pad) |
| Start line / launch area | **Throw an Egg** | shared sand band across the strip mouth with big floor text ("Launch Zone" / "Safe Zone") + chevrons from the pen |
| Strip + zones | **Throw an Egg** | long straight lane, zones of equal length with recoloured floors, water strips at borders, props per zone |
| Zone progress bar at the top during runs | **Throw an Egg** | owner kept this explicitly |
| HUD layout | **Steal An Egg** | Shop/Index left, egg/paw right, Speed + cash bottom-left italic, objective text top-centre, RUN!!-style banner ("ESCAPE!"), red Drop-style button; add TAE's 4-line stat block only if we need Power |
| Guided first loop | **Steal An Egg** | top-centre objective + red 3D floor arrows; TAE's bottom tutorial line as backup |
| Escape / catch | **Throw an Egg** | tsunami-style chaser down the strip, "You are too slow!" -> back at pen, egg lost |
| Pet billboards + cash pops, no collect pad | **both agree** | 3-line billboard + green "+$X" pops, cash straight to HUD |
| Loading screen | **neither has one** | remove ours |
| Colours/lighting | **Steal An Egg** | bright flat day, light-blue sky + white clouds, low decor density |
