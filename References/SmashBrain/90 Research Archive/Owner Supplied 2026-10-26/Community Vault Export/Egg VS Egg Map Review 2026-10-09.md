> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Map Review (2026-10-09)

Map review after **map round 3**. It compares our map with Ball VS Ball's, one camera angle at a time. Nothing in the game was changed.
Sources: [[Ball VS Ball Map References]], [[Design Rules]] "Egg VS Egg", `.tools/EggVsEgg/EggWorldBuilder.luau` (round 3, 19:38), CONTRACT.md "map round 3", and the owner's `Reference Images/EVE - BvB*` shots.

**How our views were made:** `studio.lock` was held by another agent (`ui-windows-store-hud`), so Studio was not used. I rendered the 19:40 part dump (`scratchpad/dump.txt`, which is newer than the builder) with `render_world.py`. The renders are saved in `.tools/EggVsEgg/shots_map_review_2026-10-09/`:
`01_top`, `02_spawn_front`, `03_spawn_back`, `04_side_left`, `05_side_right`, `06_arena_close`, `07_shops_left`, `08_shops_right`, `09_portal`, `10_far_end`, `11_thumb`, `12_path_walk`.
Limits of the render: the faces are flat-shaded. Glass shows as solid light blue. The black path sometimes sorts wrong and shows light. No text is drawn. **Every arena box is drawn**, but in the game a box only shows while its board is Live. Judge proportions and silhouettes from these renders, not materials or light.

Scale: avatar = 5 studs tall.

---

## 1. Top-down (`01_top` vs `EVE - BvB map top down`, `EVE - BvB map top view`)
- **BvB:** a wide central path. Measured off both owner shots, it is **about 30-35 studs** of dark navy. That is wider than the "~20" in the references note, so treat it as medium confidence; both shots agree. The two chevron lanes sit close together in the middle, about 5 studs apart. The terraces are only about 25 deep. The slabs are small (about 18 x 12-14) with lots of empty light-blue terrace around them, about 17 studs between neighbouring slabs. The plaza back edge opens straight onto the sea.
- **Ours:** the path is a narrow 22-stud channel between deep 35-stud terraces. Our slabs are 26 x 19.6 and the boxes are 25 wide, so neighbours are only about 10 studs apart and each row reads as a solid band. The 2v2 annex (104 x 32) plus its bridge hangs off the back of the plaza. From above, that turns the map into a "T" instead of BvB's island + plaza.
- **Fine as is:** two islands with sea in the neck gap, 5 + 5 boards at 36-stud spacing, cyan rims, chamfered near corners, chevron lanes.

## 2. Spawn, front (`02_spawn_front`, `12_path_walk` vs `EVE - BvB front of spawn`)
- **BvB:** from spawn you look down a wide boulevard. Live boards are about 15 studs (3 avatars) tall, and the row stays readable past them all the way to the red mascot. The plaza looks open, with shops spread around its edge.
- **Ours:** each live box is 25 x 25 (5 avatars tall), so with matches running the path becomes a **corridor of black monoliths** (`12_path_walk`). The arcade cabinet (left) and the bundle display (right) frame the path mouth well, as in BvB. The gacha machines are about 11 studs tall (2.2 avatars; BvB's are about 1.6), but they read fine. The mascot is small at the end of the corridor.

## 3. Spawn, back (`03_spawn_back`, `09_portal` vs `EVE - BvB back of spawn (spender boards)`)
- **BvB:** two spender boards in a V, the 2V2 portal between them, two glowing pedestals, a mascot ball floating above, and **open sea and sky behind**. The board titles float above the frames in big outlined letters.
- **Ours:** the V, the portal and the pedestals match. But (a) the **Wins and Streak boards** stand at the back corners (x ±35, z 136), so four boards wall in the back. (b) The **2v2 annex island** shows through under and behind the V. (c) Our titles sit inside the screens.

## 4. Arena island sides (`04_side_left`, `05_side_right`)
- **BvB:** from the sea side you see 15-stud navy cubes with wide gaps, and the terrace edge line runs unbroken.
- **Ours:** five 25-stud box backs form a **near-continuous black wall**: 25 wide on a 36-stud pitch leaves 11-stud gaps. Each box front has a neon frame (4 Glow strips), so every box carries a blue outline as well. BvB's box is one plain colour with a bevel, and the owner rule says "simple one-colour boxes".

## 5. Arena close-up (`06_arena_close` vs `EVE - BvB arena simple box`, allthings pad shot)
- **BvB:** the box is about 15 x 15 x 3, standing on the slab's far edge. The slab is about 18 x 14 with 6 x 6 hollow pink/blue squares and about 2.4-stud hexagon buttons.
- **Ours:** the pads (6 x 6, 0.35 lines), the hexagons and the slab bevel all match. **Only the box size is off** (24-stud screen, 25.2 shell). It is locked by the contract ("the sim's 22-stud playfield maps 1:1"), so fixing it is a code change, not a builder tweak.

## 6. Shops (`07_shops_left`, `08_shops_right` vs `EVE - BvB gacha machines (Balls)`, `EVE - BvB map top view`)
- **BvB:** one BUY box only, on the bundle display. Explosions is a purple machine about 1.5 avatars tall with a beam. Flyers is a crate plus big props (a shark about 6 long, a kite). Every shop reads from the plaza centre.
- **Ours:** there are **two identical glowing purple BUY boxes**: StoreStand "STORE" at (28, 101) and the bundle's BUY at (14, 89). They read as the same object twice. Cracks and Flyers are tiny: a 1.4-stud counter plus a 2.2-stud crate, so the props top out at about 1 avatar, and the Flyers rocket and UFO are about 2 studs. The Cracks beam and burst are good.

## 7. Far end + mascot (`10_far_end` vs pockettactics / techwiser / NeXa shots)
- **BvB:** a **smooth** red sphere about 18-20 studs across with white disc eyes, on a tall navy column. It is the landmark at the end of the path.
- **Ours:** the placement is right: column 12 x 12 at the path end, egg about 22 tall x 16 wide. But the egg is a **voxel stack**, and on the giant decor eggs the steps are about 6 studs high, so all four read as pixel blobs from any distance (`11_thumb`). The eyes are rectangles instead of discs. With the platform 90 studs up (owner rule), the decor eggs hang still in mid-air.

## 8. Thumbnail angle (`11_thumb`)
- The two-island silhouette, the cyan rims and the chevron "zipper" make a good thumbnail. What hurts it: the black-wall arena rows (when Live), the purple backs of four boards facing the camera, the T-shaped annex, and the blocky eggs.

## 9. Colours, glow, fonts
- The colours match BvB well: navy slabs, red/blue pads, cyan lines, purple bundle accents.
- **Glow is a bit heavy on the arena island.** Every terrace side, including the side facing the path, carries a 1.1-stud blue neon Band, a cyan top line and a blue step lip: three stripes (`12_path_walk`). BvB has only a thin cyan top line. Each box adds a neon frame on top of that.
- **Fonts:** every world label (`label()` in the builder: "Eggs", "2V2", "LIMITED", shop names, "0/2 PLAYERS", "Win 100", leaderboard titles) uses **FredokaOne**. The owner's 2026-10-09 rule says Egg VS Egg uses BvB's fonts and never FredokaOne. The UI already uses Michroma (`U.WIDE`) and BuilderSansBold (`U.FONT`).

---

## Ranked builder changes
**OK?** marks changes that touch an owner rule or taste call and need the owner's OK before building.

| # | Change | Where / numbers | OK? |
|---|---|---|---|
| 1 | **Shrink the arena box to about 16 studs** (BvB's 3 avatars tall), so live rows stop forming a black wall. | Add a sim-to-world scale `k = 0.66` (Board attr `Scale`) used by EggBoard / EggMatch / EggClient for playfield, egg sizes and Stand positions. Builder: Screen 16 x 16, shell 16.8, walls 0.4, depth 3, `sy = 0.6 + 8.4 = 9.0`, Stands ±10.5 at `sy - 1.5`, Cam at local z 22 (2v2 27), StandFloor at `sy - 4`. The egg-to-box ratio and the camera framing (box ~85% of the screen) stay the same, because everything scales together. Contract change: needs the code lead. | **Yes**: the fight view will feel different |
| 2 | **Remove the box neon frames** (4 `Glow` strips per box, 48 parts). Keep EggBoard's local bevel. | `board()`: delete the two `deco("Glow", ...)` lines. | No (follows the "one-colour boxes" rule) |
| 3 | **Move the 2v2 pair to the far end of the arena island**, delete the annex and bridge, and open the plaza back edge to the sea like BvB. | Delete `floor(-4,4,152,162)` and `floor(-52,52,162,194)`. Plaza perimeter back to a plain rectangle `(-38,152)..(38,152)`. Extend the arena island far end from `PZ0 = -112` to `-152`. `board(11, (-40, TY, -130), (-1,0,0), "2v2")`, `board(12, (40, TY, -130), (1,0,0), "2v2")`. The mascot column follows to `PZ0 + 6.5`. Chevrons stop at `PZ0 + 16`. The portal and H.Play teleport stay as they are (the server finds boards by scan). | No |
| 4 | **Change every world label to BvB fonts.** | `label()`: `FontFace = Font.fromEnum(Enum.Font.Michroma)` for titles and names, and BuilderSansBold for "Win 100" and the "Ends in" timers. Raise `UIStroke` to 2 so the thin letters stay readable. | No (owner rule) |
| 5 | **Widen the path to 30 and make the terraces 31 deep** (BvB proportions: a boulevard, not a channel). Island stays 92 wide. | `PW = 15`. Neck perimeter points `±11 → ±15` and flares `±15 → ±19`. Step lips at `±14.25`. Chevron lanes stay at ±2.5 in the middle. Board origins stay at x ±40 (the slab ends at x ±22, so 7 studs of terrace remain on the path side). | No |
| 6 | **Remove the duplicate STORE box**, and make Cracks and Flyers BvB-sized. | Delete the `StoreStand` model (EggServer already handles it being missing with `stand and ...`; the Daily Store stays on the HUD). Move Flyers to (28, 108). Shops: Counter `6 x 2.4 x 6`, crate builders `× 1.6` (origin at counter top 3.0), sign at y 11. Flyers: add a 6-stud rocket floating 6 above the crate, which the client spins slowly like `BundleDisplay.Item`. Cracks: shell `× 1.6` plus a purple neon base strip. | Light: tell the owner the STORE stand goes |
| 7 | **Make the mascot and decor eggs smooth.** | Replace the `eyeEgg` voxel stack with one Part plus `SpecialMesh{MeshType = Sphere, Scale = (1, 1.3, 1)}` (egg ellipsoid). Eyes = white Cylinder discs (d = 0.42 × width) with a grey-blue ring 0.3 thick and dark pupils. Mascot: 20 wide x 26 tall, column `12 x 12` with its top at `TY + 10` (BvB's "tall column"). Decor eggs: EggWorld bobs them ±1.5 studs over 6 s and turns them 10° each way, so they don't look stuck in the sky. That is about 10 parts per egg instead of ~30. | **Yes**: voxel to smooth is a style call |
| 8 | **Move Wins and Streak off the back edge**, so only the spender V plus the portal stand behind spawn (BvB). | Move the `Wins` / `Streak` lbBoards (12 x 15) to frame the mascot at the far end, facing spawn: (±24, TY, PZ0 + 10). Move `Pedestal3` with them to (24, TY, PZ0 + 18). This also gives the long path a goal picture. | **Yes**: owner placed boards behind spawn (that rule names the spender boards; check whether he meant all four) |
| 9 | **Less glow on the terrace side facing the path.** | `perimeter()` for each terrace: skip segment 5 (the side facing the path) for the `Band` / bottom `Edge` only, and keep the cyan top `Rim`. The black step lip (`C.Walk` → `C.Black`) then reads as part of the path. | **Yes**: the rims rule says black + blue light (outer rims are unchanged) |
| 10 | **Float the spender board titles above the frames** (BvB). | In `lbBoard`, for Spenders and Weekly only: a `floatText` "Top Spenders" / "Weekly Top Spenders" 24 x 3.5 at board top + 2.5. Shrink the in-screen Title to the list header row. | No |

Lower priority:
- Thin light-blue inset lines (0.2 wide, Neon, transparency 0.6) splitting the plaza into about 4 x 4 panels, reading through the glass.
- Cyan glow bars 10 x 0.3 at the plaza edge either side of the neck.
- Gacha machines `× 0.85` (11.2 → about 9.5 tall) if they still look big in play.

Leave as is: the islands and sea gap, 5 + 5 board spacing (36), the slabs, pads and hexes, the chevron lanes and speed, the arcade cabinet and bundle display at the path mouth, the spender V + portal + pedestals, the Cracks spotlight, Lighting (never touched), the glass floor.
