> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 7
updated: 2026-10-16
tags: [ufo-for-eggs, reference, look, throw-an-egg, world-builder, visual-bible]
---
# Throw an Egg - VISUAL BIBLE (surfaces, props, palette, arrows, pets, menus, ours vs theirs, build recipes)
Owner 2026-10-16: "the game looks pretty ugly - analyze many many many videos on Throw an Egg"; "checkered pattern should carry on to all surfaces"; "improve all models around the map"; "arrows on the ground should move"; our menus' **blue outline looks horrible**. Throw an Egg (place 90796158856427) = main reference. Research only (no Studio, no code). Builds on [[references/Throw-an-Egg-Map|Throw-an-Egg-Map]] (layout + zone list), [[references/Throw-an-Egg-UI|Throw-an-Egg-UI]] (HUD/windows), [[references/Owner-Look-Assets|Owner-Look-Assets]] (Studs variant + owner Lighting).

**Videos studied (15 Throw an Egg videos, 11 creators, UPD 1 + UPD 2, Toxic / Ruby / Gold events, all 13 zones; scratchpad only, 360-720p, contact sheets every 15/30 s + 4-10 fps clips + pixel-averaged colours + 2-4x crops):**
| Key | Video | Creator | Why |
|---|---|---|---|
| V8 | `V8nWsv18RAU` 30 min | fynzo | best 720p hub/pen/lane/sand, Gold event, Halloween board |
| FJ | `fJOiTyKGI6w` 12 min | Ananda.Z | 720p60 close-ups: chevrons, red arrow, crater, desert, Weights window |
| RT | `RTp20KKQMsM` 13 min | BemmyBlox | Toxic event, wall close-up, late zones, wheel/rebirth windows |
| I8 | `I8dStYLPqzE` 78 min | xenix | noob->late: Ruby event, mushroom, beach, candy, hacker, prehistoric |
| XM / NX / BQ | `xMRx2vIch78`, `nxZbkdrGOVg`, `buqCsSvWfgQ` | TheWhiteMusketeer | underwater, King Shark plinth, pens full of pets |
| KK | `kKspx807ur8` 45 min | (Arabic) | candyland cake, rainbow trail, stalls |
| RW | `rwtnqE3NfzM` 21 min | Roblox With Anoop | full tutorial: chevron trail + red arrow, Weights window |
| PP | `pPJepDn3Zww` 21 min | X_CAT_X (mobile) | phone HUD, stalls, mailbox |
| MA / TJ | `MAs6IhvbgMU`, `TJhMsIn06VQ` | copibori, MIMIN_GAME | start-over runs |
| 59 / T8 | `59tSrdaA2QU`, `t8NNj9qsa1w` | RocaSlow, Superlex | snowy/sakura/volcano, hub (also used in the Map note) |
| MG | `mG-XdFZKoAw` | dripkingYT | short, early game |
(`y48Q-fUYolI` was checked and is a different game - excluded.)
**Legend:** VERIFIED = seen in a frame (key + mm:ss or s). ESTIMATE = judged vs the 5-stud avatar / stud texture, confidence H/M/L. "Render" hex = averaged video pixels (TAE's lighting). "Base for us" = start colour under the OWNER's lighting (Saturation +0.7), calibrated from our own captures (our base #ADDC5E renders #90F01D in V7_1) - every base value is ESTIMATE until a Studio capture sits next to the TAEVIS frame.

Frames saved: `Reference Images\UFO for Eggs\video\TAEVIS_01..47_*.jpg` (1280 px; 44-47 are 3x close-ups). Index at the end.

---
## 1. Surfaces - material + texture rules
### 1.1 What TAE actually does (VERIFIED)
- **ONE texture everywhere: the classic Roblox studs** (raised square studs, ~1 stud per tile, ESTIMATE M vs avatar) on floors, wall faces, wall tops, rocks, tree tiers, trunks, stalls, fences, pen boards, even the giant cake/mushrooms (TAEVIS_22, 44, 46, 47; RT 225 s; FJ 21 s). Smooth parts appear only on UI-like things (signs, leaderboards text panels) and pets/eggs (voxel meshes).
- **NO checker anywhere** - floors, sand, walls are one flat colour per part. Proven with contrast x4 on V8 150 s / 390 s / 1560 s (pen, lane, sand): only the stud grid shows, no light/dark tiles. (The older "faint checker #ACEB24/#9CD420" line in Throw-an-Egg-Look.md was a compression artefact - superseded.)
- **One strong colour per surface, flat lit:** floor lime, sand pale yellow, wall face red, wall top grass, rocks purple. Shading comes only from the sun angle (wall faces in shade go darker red #AF3C46, lit upper faces #ED4C52 - TAEVIS_47).
- **Edges:** no trims, no borders between floor colours - hard straight colour changes (lime -> sand, lime -> cyan water). The only "trim" is the **grass lip** on top of every wall (1 thick slab, overhangs the red face by ~0.5-1 stud, ESTIMATE M) and the light curb on pools in later zones (TAEMAP_18, TAEVIS_25).
- **Stud direction / scale is uniform** on every part (world-aligned look; no stretched studs on big parts) - so floors read as "big Lego plates".

### 1.2 Our rule (owner override: "checkered pattern should carry on to ALL surfaces")
TAE has no checker, the owner wants it on everything -> make the checker **quiet and identical on every surface** so it reads as part of the Lego texture, not as a pattern fight:
| Surface | Checker cell (studs) | Light / dark (base for us, ESTIMATE) | Texture |
|---|---|---|---|
| Hub + pen floor | **8 x 8** (Build a Nest overlay `rbxassetid://134161170868987`, StudsPerTile 16) | floor #C2DC5A / overlay gives ~6 % darker cell | Studs variant + overlay Transparency **0.75** (now 0.55 = too loud in V7_1/V6_hub) |
| Lane floor (every zone) | **8 x 8**, same overlay, world-aligned so cells line up across section joins | zone base / same overlay | Transparency 0.75 |
| Sand (launch + hub band) | 8 x 8 | #F8DA8E / overlay | Transparency 0.8 (sand shows overlay stronger) |
| Wall inner faces | **8 x 8** on the face (side texture), cells aligned to the floor grid so the floor checker "climbs" the wall | #F8907A (lit) | Transparency 0.8 |
| Wall-top grass + terraces | 8 x 8 | zone wall-top colour | 0.75 |
| Rocks, pyramids, mesas, big blocks (>= 6 studs a side) | **4 x 4** (half cell, overlay StudsPerTile 8) | prop colour | 0.8 |
| Small props (tree tiers, trunks, fences, cones, < 6 studs) | none (too busy; the stud texture carries it) | - | Studs only |
| Water / lava strips | none - animated tile texture instead (1.5) | - | - |
- Contrast rule: the dark cell must be **4-8 % darker in V** than the light cell on screen (TAE-like calm). Check by capture: sample two adjacent cells, difference 8-16 in each RGB channel. Current V7_1/V6_hub difference is ~25-35 = too loud.
- One overlay Texture per face, never two coplanar parts for light/dark tiles (z-fighting + part count).
### 1.3 Water, lava, special floors (VERIFIED)
- Water strips: bright cyan **render #2CF1FD** (V8 180 s), flush, full lane width, ~10-12 deep; texture = light cyan tile grid (looks like a scrolling "pool tile" texture; scrolling not provable at 360-720p - ESTIMATE L). Later zones: recessed pool with a lighter curb (TAEVIS_25 beach, 38 candy).
- Hacker zone floor: charcoal with **neon-green 0/1 binary decals** and big green line shapes on floor + walls (TAEVIS_39).
- Event recolours (VERIFIED V8 1440 s Gold, RT 135 s Toxic, I8 Ruby): the whole map swaps to one hue (yellow / grey-green / red) - same parts, colours only.

---
## 2. Every prop / model type (shape language, size, colour, where, density)
General shape language (VERIFIED in all frames): **stacked boxes, stepped (terraced) silhouettes, 2-3 colours per model, studs on every face, no thin parts, no curves except voxel pets/eggs.** Proportions are chunky: nothing thinner than ~1 stud except fence rails. Props are anchored on the floor or on wall tops, rotated in 90 deg steps.
| Prop | Look (VERIFIED frame) | Size (ESTIMATE vs 5-stud avatar) | Render colours | Where / density |
|---|---|---|---|---|
| **Stepped pine** | red-orange trunk (2 blocks: wide foot + narrower post), **7-8 square foliage tiers**, bottom tier widest and taller with a flared skirt, tiers shrink evenly to a 1-2 stud cap; studs on everything (TAEVIS_47, 01, 08) | 10-16 tall, bottom tier 7-9 wide | foliage #77D12F (tiers alternate #6DD727/#62B826), trunk #C45342 | lane: **1 every 15-25 studs on each wall foot** + 1-3 per 100 studs in the middle band; wall tops: 2-4 per 100 studs; hub: along back wall (H) |
| **Purple rock stack** | 2-3 offset slabs: wide low slab + smaller higher block, sometimes a third tiny cube (TAEVIS_46, 47) | 4-7 wide, 2-4 tall | side #6A548E, top #7F5E97 | lane: 1-2 per 100 studs per side, between pines; also in hub corners |
| **Wall** | one solid block per side: tall flat red inner face, **1 grass lip slab** on top, then flat grass shoulder carrying pines/rocks; outer side steps down 2-3 terraces (TAEMAP_05, TAEVIS_21, 22) | face ~20 high (4 avatars), shoulder ~25 wide | face #E04C42 lit / #AF3C46 shade, lip #6ED92A | both lane sides, hub perimeter |
| **Pen fence** | dark red-brown square posts every ~4 studs, **2 rails**, **X-brace panels** beside the gate (TAEVIS_05, 15) | ~4 high, posts 1x1 | #A75043 (shade #9A4C43) | each pen, ~40 x 34 |
| **Pen gate kit** | navy "Upgrade Pen" board on a thick post, yellow floor pad "EQUIP BEST ANIMALS!" (flat 0.2 plate, yellow text), orange mailbox (TAEVIS_04) | board ~6x4, pad ~8x5 | navy #37435B, pad #F4E04A | 1 per pen |
| **Egg disc** | flat brown wooden disc under each growing egg + "Egg / 15m 0s" billboard + big red arrow when ready (TAEVIS_06, 15) | ~4 across | #8A5A3A | inside pens |
| **Shop stall** | red counter box + **striped awning** (red/white, yellow/white, green/white, blue/white), a voxel mascot in the stall, standing on a pink/lilac studded mat, coloured **floor ring** with the stall name in front (TAEVIS_09, TAEMAP_26) | base ~12 x 10, ~8 tall | counter #D8383A, mats #E9B7E0, rings green/yellow/blue | one row between pens and sand, ~14 apart |
| **Leaderboard slab** | tall grey-lilac stone slab (stepped top) with a dark list panel (TAEVIS_* V8 720 s, TAEMAP_25) | ~10 wide, ~16 tall | #AA9DCD | 2-3 at the hub corner |
| **Arch / event board** | 2 grey pillars, 4 black bars, orange board with dark X-brace corners + countdown text ("Gold Event In") (TAEVIS_09, TAEMAP_06) | lane width + 20 | orange #F08A3A | lane mouth only |
| **Statue plinth** | limited-pet statue (King Shark / Qilin) on a red stepped plinth with a 720/1000 counter billboard (TAEVIS_31, V8 1530 s) | plinth ~10 x 10 | red #D8383A | hub, near the lane |
| **Update board** | big TV-like board with a Halloween update picture + "NEW UPDATE?!? 4d 19h" timer, pumpkins beside it (TAEVIS_09) | ~14 x 8 | - | hub, facing spawn |
| **Zone props** | desert stepped pyramids + pink crystals (TAEVIS_19), sakura red torii + pink blossom trees + hot-air balloons in the sky (24), mushroom zone giant red caps on pale stems (36), beach palms + pool (25, 37), candy cake/cupcakes on pink floor (38, 40), underwater kelp (green zig-zag stalks) + coral (29), hacker striped cones + code walls (39) | landmarks 15-30 tall | zone-coloured | each zone keeps the pine-like rhythm: 1 prop every ~15-25 studs per side |
| **Landing crater** | ring of tilted floor-coloured stud slabs around the landed egg (TAEVIS_02, 16) | ~10 across | floor colour | runtime FX |
- Part-count feel (ESTIMATE M): pine 9-11 parts, rock 2-3, stall ~12-15, fence segment 3 (post + 2 rails). Nothing is detailed; the richness comes from **repetition + density**, not from detail.
- Density summary (ESTIMATE M, per 100 studs of lane): 8-10 pines (both feet), 3-4 rocks, 1 zone-special prop, 2-4 wall-top pines per side. Hub: clean centre, props only at the edges.

---
## 3. Colour palette per zone (render hex, VERIFIED unless noted) + harmony rules
| Zone | Floor | Wall face | Wall top | Border | Signature props |
|---|---|---|---|---|---|
| Hub / pens | lime **#B4F116** (pen #ADFA28) | red #E04C42 | grass #6ED92A | sand band #FFF57D | pines, purple rocks, stalls |
| Plains | lime #B4F116 / #AFEF19 | red | grass | cyan #2CF1FD | pines + purple rocks |
| Forest | green #7CC23A (EST) | red | grass | cyan | denser pines |
| Desert | orange sand #F2B24E (EST) | red | sand/orange | cyan | stepped pyramids, pink crystals, cactus |
| Snowy | white #FEF2F2 | red | white | pale ice | frosted pines, snowmen |
| Underwater | pale cream #CDE0C3-ish | red | cream | pool | kelp, coral |
| Mushroom | dark olive #6C8349 | red | green | blue pool | red-cap mushrooms |
| Candyland | pink #F5A8D8 / #F0A197 | red | pink | pool curb #FCCFFF | cupcakes, cake, lollipops |
| Sakura | lime #C6FF78 | red | lime | cyan | red torii, blossom trees, balloons |
| Volcano | salmon-red #C7365F | red | dark | yellow lava band #EDBE63 | dead black trees, brown mounds |
| Space | mauve-pink | red | - | - | planets, rock stacks |
| Beach | cream #FDFFE6 | red | cream | pool with grey rim | palms |
| Hacker | charcoal #3E5459 + neon green | red/green code | dark | - | striped cones, code walls |
**Why it stays harmonious (VERIFIED pattern across all zones):**
1. **Walls stay red in every zone** - one constant frame colour ties 13 zones together; only floors + wall-tops + props change.
2. **Max 3 hues per view:** floor hue + red frame + one prop accent (pine green, purple rock, pink crystal).
3. **Complementary accents:** purple rocks on lime, pink crystals on orange, red torii on lime, green kelp on cream.
4. **Same value band:** every floor is light and saturated (V 70-100 %), props one step darker, nothing near black except Hacker.
5. **Cyan water** = the universal "border" colour (until late zones), so borders read instantly.

---
## 4. Ground arrows + guide markers (the "arrows should move" order)
### 4.1 What TAE has (VERIFIED)
| Marker | Look | Behaviour |
|---|---|---|
| **Chevron trail** (tutorial guide) | a flat strip of **white chevrons (#FEFFE2 render, i.e. pure white)** lying on the floor, from the **player's feet to the current target** (throw zone, pen, Weights stall), ~3 studs wide, chevron period ~2.5-3 studs, ~8-12 chevrons visible, ends soft (TAEVIS_14, 32, 44; FJ 20.6-21.8 s, RW 50-54 s) | follows the player every frame (start point = player, VERIFIED FJ 20.6-21.8 s at 10 fps: the trail start moves with the feet); chevrons point toward the target; disappears when the step completes. Scrolling: **ESTIMATE M** - the chevron pattern shifts against the floor studs between 10 fps frames, consistent with a Beam texture scrolling toward the target at ~4-6 studs/s. |
| **Red 3D down-arrow** | big glossy red arrow (render #C90E21), ~3 wide x 6 tall, pointing down | over the egg when "Egg Ready!" (TAEVIS_15, FJ 22 s) and over the target stall (TAEVIS_33, RW 56-58 s). **Bobs** up/down ~1 stud (ESTIMATE M: tip height changes between 8 fps frames, RW 56-58 s), period ~1 s. |
| Floor rings | coloured flat rings with the stall name ("Weights", "Trails") in front of every stall (TAEVIS_09, TAEMAP_26) | static; yellow ring glows/pulses when it is the tutorial target (ESTIMATE L) |
| Safe-zone text | giant white floor text "Safe Zone" with thick black outline + red/orange shield badge with white star (TAEVIS_07, 17, 35) | static |
No permanent painted arrows on the lane floor (VERIFIED: none in any lane frame of 15 videos).
### 4.2 Spec for ours (copy the chevron trail; make our existing floor arrows move)
- **Guide trail = Beam** (client only): Attachment0 on the player's HumanoidRootPart lowered to floor height (raycast down, +0.15), Attachment1 at the target's floor point; both attachments' up axis = world Y so the beam lies flat (FaceCamera false, Segments 1, CurveSize 0).
  - Texture: one white chevron per tile (pointing along the beam), transparent background; `TextureMode = Static`, **`TextureLength = 3`** (3 studs per chevron), **`TextureSpeed = 1.6`** (~4.8 studs/s toward the target), `Width0 = Width1 = 3`, `LightEmission = 0.2`, `LightInfluence = 0`, Color white, `Transparency` NumberSequence (0 -> 1, 0.08 -> 0.1, 0.9 -> 0.1, 1 -> 1) so both ends fade.
  - Max length ~120 studs (clip to the next waypoint if farther); hide when the objective step completes.
- **If the arrows stay as floor Parts/Decals (our current red/white V shapes):** animate them like a conveyor - every arrow moves 1 spacing along its path over **0.6 s** (linear), then snaps back (TweenService on the client, repeat -1), or a Texture with `OffsetStudsV` tweened 0 -> spacing over 0.6 s. Spacing 3 studs, arrow 2.4 x 1.6, height 0.05 above floor, CanCollide/CanQuery/CanTouch false, CastShadow false. Pause when the camera is > 150 studs away (world-builder rule).
- **Target marker:** red down-arrow (render #C90E21, base #B84049 ESTIMATE) 3 x 6, 4 studs above the target, bob +-0.75 stud with a 1.0 s Sine InOut ping-pong, slow spin 0 (TAE does not spin).
- **Throw/launch area marker:** floor text only ("LAUNCH ZONE" / "SAFE ZONE" + shield) - no arrows on the lane.

---
## 5. Pets in pens (coordinator add-on)
- Pens hold many pets at once (8-16 visible, TAEVIS_13, 30); each **walks to random points inside its pen**, pauses, walks again (VERIFIED: positions change frame to frame, V8 1530-1564 s, XM 2820 s); they face the walking direction. No hopping seen in 15 videos (VERIFIED by absence at 4-10 fps). Leg swing is visible on big pets (elephant/unicorn, V8 1560 s) - simple walk cycle (ESTIMATE M). Idle = standing still (no bob seen).
- One **equipped pet follows the player** around the hub, walking a few studs behind (Capybara/Bunny, VERIFIED V8 1530 s, RW 51-53 s).
- Billboard over each pet: mutation (small grey "Normal"/"Gold"), name (big white, black outline), rarity (coloured), "+$N/s" (green); pops "+$21" float up.
- Our copy: walk speed ~4-6 studs/s (ESTIMATE), pause 1.5-4 s random, wander radius = pen interior minus 3 studs, simple 2-pose leg swing (or body tilt +-6 deg at 3 Hz while moving) - no hop.

## 6. Menus (coordinator add-on; full HUD in [[references/Throw-an-Egg-UI|Throw-an-Egg-UI]])
VERIFIED close-up TAEVIS_45 (FJ 198 s Weights), TAEVIS_23/27/42/43 (wheel, rebirth, upgrades, playtime):
- **Outline: thin BLACK, ~2 px at 720p (~3 px at 1080p), square corners on the window** - never a coloured/blue outline. Header and body share the same black edge.
- **Header bar:** solid colour per window (Weights gold #F8D02F with a faint stud texture, Trails green, Rebirth purple, Upgrades blue), ~13 % of the window height, title left-aligned white with black stroke (FredokaOne-like), **red square X** with white X inside the header at the right.
- **Body:** dark olive/charcoal **semi-transparent** (~35-45 % see-through: the world shows through, #3B563F-ish over green), no gradient.
- **Cards:** darker translucent panels with a 1-2 px black edge, **padding ~10 px (1.5 % of screen height)** inside the window, **gaps ~10-12 px** between cards, item name white top-left, big item art centred, stat line in orange/yellow "+17 Power/s", 2 buttons at the bottom (rainbow Robux price, green cash price) each with a black 2 px edge.
- Scroll bar: thin bar under the cards with a small yellow pill thumb.
- Our fix: replace the blue UIStroke on every window with **UIStroke Color #111111, Thickness 2-3 (scale with screen), LineJoinMode Miter**, square or 4 px corners; inner padding UIPadding 10 px; card gap UIListLayout Padding 10 px; body BackgroundTransparency 0.35 dark.

---
## 7. Polished (TAE) vs ours - 20 biggest visual differences, ranked
Ours = `Screenshots\V6_*` / `V7_*` (V7_1 spawn pen, V6_hub, V6_launch, V6_flight_z1/z2/z5, V6_plots, V6_leaderboards, V7_3/8/9). Compare side by side with the TAEVIS frame named in each row.
| # | Difference (TAE vs ours) | Fix (concrete) |
|---|---|---|
| 1 | **Walls:** TAE = one tall flat red face + one grass lip (TAEVIS_22/47); ours = 3-4 thin salmon/green terrace stripes facing the lane (V6_hub, V6_flight_z1) that read as orange "steps" | Inner face one solid block per segment, ~20-24 high, base #F8907A, 8x8 checker overlay 0.8; **one** grass lip slab on top (1.5 thick, overhang 0.75 inward, base #93C85F); move any terraces to the OUTER side only |
| 2 | **Lane floor colour** too dark/blue-green in later zones: forest #4EA251, Stomp Valley muddy olive #959454 (V6_flight_z2/z5) vs TAE light saturated floors | Every zone floor V >= 70 %: Mossy Hollow base #9DBC6A, Sunny Dunes #F3C386, Frosty Peaks #F4F6F8, Stomp Valley warm jungle #B7C46A (not olive); capture-check |
| 3 | **Pines:** ours = green stepped cone, trunk hidden, same green for all tiers (V6_hub right, V7_3) vs TAE trunk visible + 7-8 tiers alternating 2 greens + flared bottom tier | Use recipe 8.1; trunk must show 2-3 studs under the bottom tier |
| 4 | **Prop density:** ours ~2-4 pines per 100 studs, long empty runs (V6_flight_z5) vs TAE 8-10 pines + 3-4 rocks per 100 studs | Place by recipe 8.6 rhythm: every 18 studs along each wall foot alternating pine / pine / rock-stack, jitter +-4 |
| 5 | **Checker too loud** (owner wants it on all surfaces): V7_1/V6_hub cells differ ~25-35 RGB; TAE has a calm stud-only look | Overlay Transparency 0.55 -> 0.75 (floors), 0.8 (walls, sand); add to walls/rocks/wall-tops so it is everywhere but quiet (section 1.2) |
| 6 | **Hub floor lime** ours #90F01D (greener) vs TAE #B4F116 (yellow-lime) | Base #ADDC5E -> **#C2DC5A** (ESTIMATE), re-capture |
| 7 | **Sand** ours #F2D96D (darker, orange-ish) vs TAE #FFF57D (pale lemon) | Base #F5C584 -> **#F8DA8E** (ESTIMATE) |
| 8 | **Guide arrows** ours = small static white "V"s scattered on a sand path (V6_hub) vs TAE continuous white chevron trail from feet to target | Section 4.2 Beam (TextureSpeed 1.6, length 3, width 3) |
| 9 | **Hub path:** ours has a sand path strip down the hub (V6_hub) - TAE hub is one lime field, sand only as the band at the lane mouth | Remove the sand path; keep the full-width sand band only |
| 10 | **Fences:** ours = black/grey posts with orange rails, posts thick 2x2 (V7_1, V6_plots) vs TAE red-brown thin posts + 2 rails + X-brace by gate | Fence recipe 8.3, one colour #8A4A32 base for posts and rails |
| 11 | **Pen boards / signs** ours = navy boards on black legs at odd heights, many per pen (V7_1, V6_plots) vs TAE 1 navy board on a thick post + 1 yellow EQUIP pad at the gate | One "Upgrade Pen" board per pen at the gate; trainer boards only above the trainers; no black legs (navy post 1.5x1.5) |
| 12 | **Wall tops empty** in our lane (V6_flight_z1: bare green shoulders) vs TAE pines + rocks on every wall shoulder (TAEVIS_21) | 2-4 props per 100 studs per shoulder, recipe 8.6 |
| 13 | **Zone borders:** ours thin blue line (V6_flight_z1) vs TAE ~10-12 deep bright cyan strip full width | Water strip 12 deep x full width, base #84EEF3, flush -0.2, tile texture |
| 14 | **Lane-middle props** are too few and tiny (V6_launch: small purple cubes) | Middle band: 1 cluster per ~60 studs (pine + rock), never on the centre 20-stud flight line |
| 15 | **Stalls missing/plain**: TAE striped awnings + mats + floor rings make the hub colourful (TAEVIS_09) | Recipe 8.4 for every shop pad / Sell stall / Index stall |
| 16 | **Leaderboards** ours = navy panels in grey frames (V6_leaderboards) vs TAE lilac stone slabs with stepped tops | Recipe 8.5: slab #B8ADD6 base, stepped top 3 tiers, dark list panel inset |
| 17 | **Arch board** ours yellow "UFO FOR EGGS" plate with black bars reads fine but the pillars are blue-grey and short; TAE pillars grey, board orange with X-brace corners and live text | Board #F08A3A base, dark X-brace corner squares, pillars #8A8C96, text = live event/zone timer |
| 18 | **Launch zone pads:** ours big black/navy pads + white outlines on the sand (V6_eggs, V6_launch) vs TAE plain sand + giant text | Pads 0.2 high, navy #2A3446 with thin white rim, 10x10, or remove visuals if gameplay allows |
| 19 | **Pets static** (ours stand on discs) vs TAE pets wander + 1 follows the player | Section 5 wander spec |
| 20 | **Menus** blue outline + rounded big corners vs TAE thin black outline, square, translucent dark body | Section 6 |
(Also seen, lower: TAE has a big update board + statue plinth at the hub = landmarks; our hub has none -> add 1 landmark facing spawn.)

---
## 8. Build recipes (world-builder agent: follow exactly; every part Plastic + MaterialVariant "Studs", anchored; decoration CanCollide/CanQuery/CanTouch false, CastShadow true for props > 4 studs; colours are base-for-us ESTIMATE - capture and nudge +-10 %)
### 8.1 Stepped pine ("TAE pine", 10 parts, ~14 tall)
| Part | Size (X,Y,Z) | Centre Y | Colour |
|---|---|---|---|
| Trunk foot | 3 x 1 x 3 | 0.5 | #C3766A |
| Trunk post | 2 x 3 x 2 | 2.5 | #C3766A |
| Tier 1 (skirt) | 8 x 2 x 8 | 4.5 | #99C463 |
| Tier 2 | 7 x 1.5 x 7 | 6.25 | #86AE56 |
| Tier 3 | 6 x 1.5 x 6 | 7.75 | #99C463 |
| Tier 4 | 5 x 1.5 x 5 | 9.25 | #86AE56 |
| Tier 5 | 4 x 1.5 x 4 | 10.75 | #99C463 |
| Tier 6 | 3 x 1.5 x 3 | 12.25 | #86AE56 |
| Tier 7 | 2 x 1.5 x 2 | 13.75 | #99C463 |
| Cap | 1 x 1 x 1 | 15.0 | #86AE56 |
- Tiers stack face-to-face (no overlap, so no z-fighting). Variants: scale 0.7 / 1.0 / 1.3 (random), yaw 0/90 only. Snowy: tiers #F4F8FB + #BFD8EE alternating; Sakura: #F6B8D6 + #E896BE; Volcano: dead tree = trunk 2x8x2 #3A3036 + 2 branch blocks.
### 8.2 Purple rock stack (3 parts)
Slab 7 x 2 x 5 (#8C7595) + block 4 x 2.5 x 3 offset +1.5 X, on top (#9E80A0 top colour via separate part or same) + cube 2 x 1.5 x 2 offset -2 X on the slab. Random yaw 0/90/180/270. Desert variant #E8B070, Snowy #D8E2EE, Volcano #6E5048.
### 8.3 Pen fence segment (per 4 studs, 3 parts)
Post 1 x 4 x 1 at each 4-stud mark (dedupe corners), rail 4 x 0.5 x 0.5 at Y 1.6 and Y 3.2, colour #8A4A32 (posts) / #9C5A3C (rails, lift rails 0.02 so they never share a face with posts). Beside the gate: 2 X-brace panels (2 diagonal 0.5 x 4.6 x 0.5 at +-45 deg inside a 4 x 4 frame).
### 8.4 Shop stall (~13 parts)
Mat 14 x 0.2 x 12 #E9B7E0; counter 10 x 3.5 x 3 #D8383A; 2 corner posts 1 x 7 x 1 #D8383A; awning = 5 alternating stripes 2.4 x 0.6 x 6 (stall colour + white #FFFFFF) tilted 15 deg forward at Y 8; back board 10 x 4 x 0.5; floor ring in front: Cylinder 0.15 x 9 x 9 rotated flat, stall colour, SurfaceGui name text (white + black stroke). Mascot = voxel pet on the counter.
### 8.5 Leaderboard slab (5 parts)
Slab 10 x 14 x 2 #B8ADD6, stepped top 3 tiers (8x1x2, 6x1x2, 4x1x2), dark inset panel 8.5 x 11 x 0.2 (#2A2F45) with SurfaceGui list; base plinth 12 x 1 x 4 #9C90BE.
### 8.6 Lane dressing rhythm (per 100-stud lane section, each side)
- Wall foot (6 studs from the face): positions every 18 studs (+-4 jitter): pine, pine, rock, pine, pine(scale 1.3), rock -> ~6 props per side per 100.
- Middle band (between 25 and 55 studs from the centre line, never within 10 of centre): 1 cluster per 60 studs = pine + rock.
- Wall shoulder top: 3 pines + 1 rock per 100 studs, 4 studs from the inner edge.
- Every 250 studs: section border = water strip (12 deep); every real zone border: floor + wall-top + prop-set swap (Map note e.7-8).
### 8.7 Wall segment (per 50 studs, 3 parts + checker)
Face block 30 W x 22 H x 50 L (inner face at |x| = 80) #F8907A + 8x8 overlay Texture on the inner face (Transparency 0.8, world-aligned); grass lip 31.5 x 1.5 x 50.04 at the top (overhang 0.75 inward, length +0.04 to avoid a seam z-fight with the next lip -> instead alternate lips +0.1 in Y), base #93C85F; outer terrace 8 W x 14 H x 50, one step lower, same colours.
### 8.8 Chevron guide (client) - section 4.2. Red target arrow: shaft 1.2 x 3 x 0.8 + head = 2 WedgeParts (3 x 2.5 x 0.8) #B84049, Neon off, bob script client-only.

---
## 9. Frame index (TAEVIS_*, `Reference Images\UFO for Eggs\video\`) - source key + seconds
| File | Source | Shows |
|---|---|---|
| 01_launch_sand_lane_pines_rocks_walls | V8 390 | sand + lane, pine line, rocks, red walls (THE reference view) |
| 02_plains_crater_water_strip | V8 180 | crater, cyan strip |
| 03_flight_lane_pine_line_rocks | V8 30 | flight view, density |
| 04_pen_gate_equip_pad_fence | V8 120 | EQUIP pad, fence, board |
| 05_pen_fence_xbrace_hub_floor | V8 150 | X-brace, pets, billboards |
| 06_pen_chicken_egg_on_disc | V8 270 | egg on disc, pen |
| 07_safe_zone_floor_text_close | V8 540 | Safe Zone text |
| 08_lane_from_sand_pines_both_edges | V8 690 | pine line both edges |
| 09_hub_stalls_arch_sign_update_board | V8 750 | stalls, arch board, update board |
| 10_perfect_throw_sand_rock | V8 870 | sand, rock |
| 11_gold_event_pen_billboards / 12_gold_event_sand_recolour | V8 1440 / 1470 | event recolour |
| 13_pen_pets_follow_wander | V8 1560 | pets in pen |
| 14_white_chevrons_pen_floor / 44_closeup_chevrons_studs | FJ 21 | chevron trail (close-up 3x) |
| 15_red_down_arrow_egg_ready | FJ 22.2 | red arrow, Egg Ready |
| 16_gold_crater_tilted_stud_blocks | FJ 80 | crater |
| 17_safe_zone_shield_text_throw_btn | FJ 105 | shield + text |
| 18_forest_border_water_pine | FJ 115 | border strip |
| 19_desert_stepped_pyramids | FJ 150 | desert |
| 20_weights_menu_panel / 45_closeup_menu_card | FJ 198 | window style |
| 21_toxic_event_wall_top_pines | RT 135 | wall shoulders with pines |
| 22_wall_face_studs_grass_lip_rock / 47_closeup_wall_lip_pine | RT 225 | wall + pine + rock close-up |
| 23_spin_wheel_ui / 27_rebirth_window / 28_active_pets_panel | RT 105 / 300 / 465 | UI |
| 24_sakura_torii_balloons | RT 375 | sakura |
| 25_beach_pool_palm_border | RT 705 | pool border |
| 26_gold_desert_flight | RT 765 | event desert |
| 29_underwater_kelp_pool / 30_pen_many_pets / 31_hub_king_shark_plinth | XM 2805 / 2820 / 2835 | underwater, pets, plinth |
| 32_chevron_trail_pen_to_shop / 33_red_arrow_over_weights_stall / 34_weights_menu_tutorial | RW 52 / 57 / 61 | tutorial guides |
| 35_safe_zone_shield_excellent | I8 2610 | shield badge |
| 36_mushroom_zone_red_caps / 37_beach_cream_floor_palms / 38_candy_pool_border_pink_rocks / 39_hacker_zone_code_floor_cones | I8 2730 / 2760 / 2790 / 4110 | late zones |
| 40_candyland_cake_prop / 41_rainbow_trail_lane_from_above | KK 1560 / 1650 | candy, overhead lane |
| 42_upgrades_window / 43_playtime_window | V8 660 / 720 | UI |
| 46_closeup_rock_stack_sand_studs | V8 390 crop | rock + sand studs |

## Open
- Chevron scroll speed and water-texture scrolling need 60 fps 1080p footage with a still camera (owner could record 10 s in-game) - both ESTIMATE.
- Exact stud scale (1 vs 2 per stud) - compare our capture next to TAEVIS_44 at the same camera distance.
