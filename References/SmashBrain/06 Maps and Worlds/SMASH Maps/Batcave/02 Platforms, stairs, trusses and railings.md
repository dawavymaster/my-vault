---
title: "02 Platforms, stairs, trusses and railings"
tags: [maps, batcave, training-grounds, brief, blender, structure, stairs, railings, collision]
date: 2026-10-21
status: production-brief
---
# 02 Platforms, stairs, trusses and railings (the steel world)

Related: [Batcave 322 master brief](00%20Batcave%20322%20-%20master%20brief.md) · [03 The Bat-Computer terrace](03%20The%20Bat-Computer%20terrace.md) · [04 Vehicle bay](04%20Vehicle%20bay%20-%20tunnel,%20driveway,%20turntable,%20Batmobile.md) · [05 Suit vault and penny](05%20Suit%20vault%20and%20trophy%20ledge%20%28the%20penny%29.md) · [07 Lighting](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [08 Gameplay and collision](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md)

This is the Structure builder's brief: every walkable or load-bearing piece of steel in the Batcave. Read the master first. The master wins over this chapter, and the owner's newest words win over both.

All coordinates are **local** (X east, Y up, −Z north; add 6000 to X for world). **NEW** marks a value this chapter introduces.

> **Layout revision (2026-10-21).** This chapter is built on the lead's Phase B blockout, which replaces parts of the master site plan. See [master brief, section 15](00%20Batcave%20322%20-%20master%20brief.md) and `Blender/Batcave322/Blockout/out/BLOCKOUT_NOTES.md` + `blockout_layout.json`. The changes that matter here:
> - the terrace is at **Y 27**;
> - the causeway landing is at **Y 15**;
> - there is a new **Y-15 west bridge**;
> - the west wing is now a straight stair at x −55..−41;
> - there are two **gantry bridges**;
> - the turntable is at **(115, 3, 15)**;
> - there is a **spawn balcony at Y 11**;
> - the clean fight zone is **z 0..48**;
> - the vault floor is at **Y −1**.
>
> Where chapters 03, 05, 07 or 08 still quote the old layout, the revision wins. Section 1.3 lists what each of them must update.

## 1. Scope and interfaces

### 1.1 What this chapter builds

**Built here:**
- **Training Deck structure:** plate field, inlays, kerbs, fascia, trusses and columns.
- **Spawn balcony** and its stair.
- **Central causeway:** two bridges, two flights and the Y-15 landing.
- **West side:** the wing stair, its landing and the Y-15 west bridge.
- **Gantry:** both gantry bridges and the whole tower (columns, decks, stairs, bracing, corbels, roof, lamp heads, lenses, pole floods).
- **Bridges** to the turntable and to the vault, plus the vault entrance landing and its 4-riser stair.
- **Shared detail:** every railing, guard box, LED dash, grate, cable tray and modelled bolt on the above.
- **The steel kit** `Blender/Batcave322/Structure/kit_steel.py`, which 03 and 05 import read-only (03 I-02c and 05 already expect this path).

**Not built here:** the terrace slab (03); the turntable, rim and driveway (04); the vault room and penny ledge (05); rock and its blocking boxes (01, 08); every Light object (07); anchors, floor inlays and the exit tube (08).

### 1.2 Interface lines

At every interface this chapter's plates stop 0.05 short and a KJ joint cover (0.8 wide, from Y T − 0.05 to T + 0.06) bridges the seam. Collision tops on both sides must be identical (± 0.005).

| Neighbour | Line (local) | Their side |
|---|---|---|
| 03 terrace front | z −108, x −18..18, Y 27.000 (bridge 2) | terrace newels move to x ±18.75 (03's own rule, ±(W/2 + 0.75)) |
| 03 terrace east | x 45, z −113..−123, Y 27.000 (catwalk) | 03's optional link I-02d moves to this band and height |
| 04 turntable | rim at x ≈ 89 (arc r 26 about (115, 3, 15)), z 8..22 | walk-surface collision top 3.000 at the joint (the blockout disc top 3.1 is visual only); rim opening 14 wide |
| 05 penny ledge | x −95, z −57..−67, Y 15.000 (west bridge) | ledge rail opening z −57..−67; arrival zone x −95..−107 kept empty |
| 05 suit vault | entrance landing x 80..96, z 58..76 at Y 3, stair to the Y −1 floor (4.6) | the vault floor leaves this footprint out; walls stand ≥ 0.06 clear of it |
| 01 rock | everywhere | rock stays ≥ 1.0 outside every floor and guard box, and ≥ 11 above every walk surface |
| 06 water | abyss plane Y −85 | columns pass through it (they intersect, they never share a face) |
| 08 inlays | deck and balcony plate tops at Y 3.000 / 11.000 | station discs and the spawn disc float ≥ 0.06 above the plate tops |

### 1.3 Requests to other chapters

1. **08:** `ZipTarget` (0, 12, −38) no longer exists, and the revised causeway has no railing-free lip. 08 re-sites the grapple target (candidate: the head of stair 1, (0, 15, −47.6), if ZipLedgeAssist accepts it) and re-cuts its camera margin and deck zones for the balcony and the clean zone z 0..48.
2. **08 mat plates are 8.25 × 8, not 8 × 8:** 16 whole plates across x −66..66, with seams on x = 0 and z = 0.
3. **07:** place the L15/L16 carriers within 6 studs of a gantry lens (4.7). L13's lamp boxes go on the bridge-1 mouth newels at (±18.45, 7.6, −15.0), facing south.
4. **New material keys:**
   - `LensWarm`: Neon `#FFE7C7`, the colour 07 specifies.
   - `PaintAmber`: `#C98B2B`, matte, for 08's 0.3-wide hazard trim.
   - `SteelPlateMat`: a texture set at 08's clean-zone value `#30353D`.
5. **Gantry Tower:** **four corner columns only** (mid-face columns would block both bridge entries and the stair bands). Each 24-riser rise is **two 12-riser flights** with a mid landing, because the blockout's straight 24-riser runs break the ≤ 12 rule. The blockout's L2 east balcony is dropped; the L3 west balcony stays.

## 2. Intent and reference receipts

The steel leads the eye to the Bat-Computer, carries the player on readable routes with real landings ([Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md)), and looks load-bearing: slabs on girders, girders on columns that drop into the fog (master 5.3). The deck must read as **floating over the abyss** on its west and east edges, with the truss underside visible.

Write these receipts into `Blender/Batcave322/out/RECEIPTS.md` (each reference was opened and cropped):

| Ref, region | Observed | Adapted as |
|---|---|---|
| ref1 centre (x 33–62 %, y 50–75 %) | parallel stair runs with closed box stringers and open treads; posts, top rail and mid rail; square newel blocks taller than the rail at the stair heads; cyan dots at the feet and heads | KS, KR, KN, KD |
| ref1 left, lower | big slabs with staggered rectangular plate seams, a thick fascia, Pratt trusses with verticals underneath, cantilevered corners | running-bond plates, KE, KT |
| ref1 right quarter | a tower of massive square columns crowned by heads with warm downlights, at stepped heights; a railed level with triangular corbels; heavy X-bracing with bolted centre plates; a side stair | the Gantry Tower (4.7) |
| ref2 | perforated grates in solid frames; dark seamed plates; a foreground railing above a short stair down; twin square floods | KG, the vault entrance (4.6), KF |
| ref3 right | floods on thin poles; an A-frame braced platform; railed stairs | pole floods on gantry L3 |
| ref4 | a broad central stair band leading to the alcove; regular square plates; edge dots | causeway flights on the axis, the plate grid, dash lines |

## 3. Construction rules

### 3.1 The numbers

| Rule | Value |
|---|---|
| Walk top T | the collision top; the plate field top equals T exactly |
| Plate field | one closed slab per piece, T − 0.40..T, with **modelled seam grooves 0.15 wide × 0.04 deep** (45° walls) |
| Under-deck beams | T − 0.40..T − 2.00 (the deck underside is Y 1); trusses hang below |
| Kerb/fascia | from E − 0.05 to E + 0.45 outward of the nominal edge E. Its top is T + 0.30 on the deck and balcony, where it carries the LED base dashes, and T + 0.10 elsewhere. Its bottom is T − 2.00 |
| Riser / tread | **1.000 / 1.600**, pitch **32.005°**, open risers |
| Flight footprint | n × 1.6, which includes a **flush top step** at the upper level (the blockout convention) |
| Risers per flight | ≤ 12 |
| Clear widths (between stringer or guard faces) | main ≥ 12, secondary ≥ 8 (08 §1.5) |
| Landing depth | ≥ the clear width of the widest flight it serves, and ≥ 8 |
| Headroom | ≥ 10 over every off-deck walk surface; ≥ 11 jump clearance under overhangs (08). Stacked stairs repeat every **24** studs |
| Railing | top of top rail **T + 3.50**; posts ≤ **4.0** apart (7.1) |
| Guards (collision) | deck: Y 3..15. Balcony abyss edge: Y 11..23. Every other route: T..T + 4.5. Gantry L2/L3: T..T + 6. Always in the railing's inner plane (08 §5.1) |
| Coplanar rule | no two same-facing faces within 0.05 of each other may overlap in plan (section 11) |

### 3.2 Clearance sheet

Per [Clearance envelopes for walking turning and dashing](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md), only the deck's clean zone is a fight space; everything else is a route.

| Route type | Instances (clear) | Check |
|---|---|---|
| Main straight | causeway bridges 35.3, gantry bridge 11.4 → widened to **12.6 outer** (see 4.5), turntable and vault bridges 13.4 | dash along and across |
| Main stair | causeway flights 23.4, balcony stair 23.4, wing stair 13.4 | dash up and down; sideways along the rails |
| Secondary | west bridge 9.4, catwalk 9.4, tower flights 8.0, vault stair 12.0 | two players passing |
| Turn landing | wing landing 14 × 24.4, causeway landing 36 × 24.8, tower mid landings 8 × 18 | turn while dashing |
| Decoration | trays, corbels, lenses | never inside a clear width, never below T + 11 over a route |

The 10/11 headroom rules cover a hero 1.6 × R6 (8 tall) until 08 measures the largest roster silhouette.

### 3.3 Spawn sight line (replaces 03 I-02b for the balcony eye)

No opaque steel may rise above the line from the spawn eye (0, 16.5, 72) to the screen's bottom edge (0, 35, −146.5):
- the line is **y = 16.5 + 0.0847·(72 − z)**;
- it applies inside the screen wedge **|x| ≤ 0.133·(72 − z)**;
- values: Y 26.8 at z −49.2, Y 30.5 at z −93.2, Y 31.7 at z −108.

Open railings may cross the line. Consequences:
- the head of stair 2 gets plain end posts, not newels (a newel would reach Y 31.6 at x ±12, inside the wedge);
- every other causeway element stays at least 1 below the line.

## 4. Site layout

### 4.1 Training Deck (x −70..70, z −15..85, top Y 3)

| Area | x | z | Plating and contents |
|---|---|---|---|
| Mat (clean fight zone) | −66..66 | 0..48 | 16 × 6 plates of **8.25 × 8** in `SteelPlateMat`; nothing else |
| Mat-edge inlay | x ±66; z 0; z 48 | | 0.6 wide, `SteelBrushed`, top exactly 3.000, grooved on both sides (08 §1.3) |
| South deck | −70..70 | 48..85 | 8.25 × 8 plates in `SteelPlate`; 2 hatches at x ±(41.25..49.5), z 64..72; the balcony stands on x −22..22, z 62..85 |
| West/East bands | ±(66.3..70) | −0.3..85 | 3.7 × 8 plates; amber trim; kerb with LED base dashes |
| Junction strip | −70..70 | −15..−0.3 | 8.25 × 7.35 running bond. Outer row: 4 grates at x −66..−57.75, −33..−24.75, 24.75..33, 33..41.25 (each ≥ 2.75 from a mouth) |
| Corner masts (08) | (±68, 3, −13), (±68, 3, 83) | | mast 0.5 dia, 24 sides, to Y 13, with a twin square flood head to Y 14 in `LensWarm`; no Light |

**Edge detail, outward from the plates:**
1. **Plate field** runs to E − 0.65.
2. **Amber trim** (`PaintAmber`), E − 0.65..E − 0.35, top 3.000.
3. **Plate field** again, to E − 0.05.
4. **Kerb**, carrying the railing.

LED dashes sit on the **kerb's inner face** at Y 3.15, every 3.2 (07 §6, deck class). Seen from the spawn eye they draw converging lines towards the causeway.

**Mouths in the deck guard:**

| Mouth | Edge | Span |
|---|---|---|
| Wing stair | north | x −55..−41 |
| Causeway | north | x −18..18 |
| Gantry bridge | north | x 49.7..62.3 |
| Turntable bridge | east | z 8..22 |
| Vault bridge | east | z 62..76 |

Every other edge gets a railing and a guard, including the north edge between mouths. South of x ±22 the deck rail stops where the balcony's side bulkheads meet the south edge (z 85).

**Substructure (the floating read):**
- **Columns:** six C3 at **x ±50** × z −8, 35, 78, each down to Y −90. Nothing stands under the west or east edges.
- **Trusses:**
  - **Edge trusses:** Pratt, 4.0 deep (top chord top Y 1.10), under all four edges.
  - **E–W trusses:** at z −10, 35, 80. They cantilever 20 studs past the columns to the side edges, so the west and east faces show open truss undersides against the abyss.
  - **N–S trusses:** along x −50, 0 and 50.
- **X-bracing:** between the column pairs, Y 1 to −23, on the N–S lines only.

### 4.2 Spawn balcony (NEW, lead)

| Piece | Footprint | T |
|---|---|---|
| Balcony | x −22..22, z 62..90 | 11 |
| Balcony stair BS | x −12..12; first riser z 49.2, last z 60.4, flush top step z 60.4..62 | 3 → 11, 8 risers |

- `Spawn` (0, 11, 72) and `ExitPortal` (0, 11, 86) are 08's anchors.
- Over the deck (z 62..85) the balcony is a closed plinth whose bulkhead faces (Y 3..11) carry framed recessed panels. Over the abyss (z 85..90) it cantilevers on 2.5-deep trusses.
- **Railings:**
  - north edge at x ±(12..22), a drop of 8 to the deck: guard T + 4.5;
  - east and west edges: guard T + 4.5;
  - south edge (abyss, behind the portal): guard **Y 11..23**, so new players can never fall.
- **Stair:** BS is 24 outer (clear 23.4). Its foot at z 49.2 sits just outside the clean zone (z 48), and its newels sit at the foot only.

### 4.3 Central causeway (lead values)

| ID | Piece | Footprint | T | Clear |
|---|---|---|---|---|
| CB1 | Bridge 1 | x −18..18, z −15..−30 | 3 | 35.3 |
| CS1 | Stair 1 | x −12..12, z −30..−49.2 (top step −47.6..−49.2) | 3 → 15 | 23.4, 12 risers |
| CL | Landing | x −18..18, z −49.2..−74 | 15 | 36 × 24.8 |
| CS2 | Stair 2 | x −12..12, z −74..−93.2 (top step −91.6..−93.2) | 15 → 27 | 23.4, 12 risers |
| CB2 | Bridge 2 | x −18..18, z −93.2..−108 | 27 | 35.3; meets the terrace |

**Stairs:** both flights are ref4's broad axis band, with ref1's twin stringer-and-rail lines. Each has three 0.6 × 0.9 spine beams (x 0, ±6). Newels stand at both feet and at the head of CS1 (Y 19.6, below the 3.3 line); CS2's head has end posts only.

**Landing edges:**
- CL's west edge has the west bridge mouth at z −57..−67.
- CL's south edge at x ±(12..18) and its north edge at x ±(12..18) are free edges with railings.

**Supports:** C2 columns at (±14, −28), (±14, −52), (±14, −72) and (±14, −95). Pratt trusses 2.5 deep under every edge. 07's S3 pool lands on CL at (0, 15, −62).

### 4.4 West wing and the Y-15 west bridge (lead values)

| ID | Piece | Footprint | T | Clear |
|---|---|---|---|---|
| WS | Wing stair (from the deck's north edge) | x −55..−41; first riser z −15, top step z −32.6..−34.2 | 3 → 15 | 13.4, 12 risers |
| WL | Wing landing | x −55..−41, z −34.2..−57 | 15 | 14 × 22.8 |
| WB | West bridge | x −95..−18, z −57..−67 | 15 | 9.4 (secondary) |

- WB links CL (at x −18) to the penny ledge (at x −95, 05); its south edge opens to WL over x −55..−41. Arriving at the ledge you face west, with the penny ahead-left and the falls behind it.
- **Supports:** WB has C2 pairs at x −30, −68 and −86, with an under-slung 3.0-deep Pratt truss along its 77 studs. WL has 4 columns (blockout: x −58.5..−46, z −64..−38).

### 4.5 Gantry bridges (lead values)

| ID | Piece | Footprint | T |
|---|---|---|---|
| GB-N | Deck → gantry, north leg | x 50..62, z −15..−100 | 3 |
| GB-E | East leg into L1 | x 50..95, z −100..−112 | 3 |
| CW | Terrace → L2 catwalk, level | x 45..95, z −113..−123 | 27 |

- **Widths:** GB is 12 outer (clear 11.4). It is a main route (08 asks ≥ 12), so build it **12.6 outer, x 49.7..62.3, z −99.7..−112.3**; the lead's footprints move 0.3 at each edge. CW is 10 outer (clear 9.4, secondary).
- **Decks:** both have a central 4-wide grate strip between plate strips.
- **Supports:**
  - GB: C2 piers at z −35, −55, −75 and −95 (x 51.5 / 60.5), and at x 72 and 88 on the east leg.
  - CW: T-head piers at x 62 and 78.
- **Trusses** are 2.5 deep under GB and 3.0 deep under CW.

### 4.6 Turntable and vault bridges, vault entrance (lead values + NEW detail)

| ID | Piece | Footprint | T |
|---|---|---|---|
| TB | Turntable bridge | x 70..89, z 8..22; east end cut to the rim arc | 3 |
| VB | Vault bridge | x 70..80, z 62..76 | 3 |
| VL | Vault entrance landing (NEW) | x 80..96, z 58..76; a solid steel plinth from Y −1 | 3 |
| VS | Vault stair (NEW), descending east | x 96..102.4, outer z 62.7..75.3; top step x 96..97.6 | 3 → −1, 4 risers |

VL is ref2's foreground: the lead's vault camera (90, 8.5, 60) stands on it and looks SSE over the **foreground railing** on its south edge (z 76), with VS dropping away on the left. VL's north edge (the abyss) gets a railing, closing the gap the blockout self-grade flagged.

TB has a mid pier at x 80. VB spans 10 on trusses alone.

### 4.7 Gantry Tower (x 95..135, z −130..−90; levels 3/27/51; top frame Y 73..76)

**Frame:**
- **Corner columns** (5.0 × 5.0, centred on the corners, as in the blockout):
  - south pair: to Y 80, with heads 6 × 6 × 3 at Y 80..83;
  - north pair: to Y 90, with heads at Y 90..93. That is ref1's stepped crown.
- **Perimeter girders** 3.0 deep under every level, with secondary beams every 5.
- **Corbels** (triangular plates, 1.2 × 1.6 × 0.16) every 4 under the perimeter girders.
- **Roof:** box-beam frame at Y 73..76 on the perimeter and on x 115 / z −110. Canopy plates at Y 76.0..76.4 everywhere except the NW bay, which is an open beam grid against the cave.
- **Lamp heads:** each head has 4 `LensWarm` discs (0.9 dia, in 1.1 cups) on its underside.

**Stair core** (south side; two 12-riser flights per 24-stud rise; clear 8.0):

| Item | Value |
|---|---|
| Band A (east-rising) | outer z −90.6..−99.2, centre −94.9 |
| Band B (west-rising) | outer z −100.0..−108.6, centre −104.3 (gap 0.8) |
| G1 (A) / G3 (A) | footprint x 103..122.2, 3 → 15 / 27 → 39 |
| ML15 / ML39 mid landings | x 122.2..130.2, z −90.6..−108.6, at Y 15 / 39 |
| G2 (B) / G4 (B) | footprint x 122.2..103, 15 → 27 / 39 → 51 |
| L2 / L3 west landing | x 95..103, z −90..−108.6 (G2/G4 arrive here; G3 departs from L2) |

**Levels:**

| Level | T | Walk area |
|---|---|---|
| L1 | 3 | full 40 × 40. GB-E arrives at x 95, z −100..−112 |
| L2 | 27 | main x 95..135, z −108.6..−130, plus the west landing. CW arrives at x 95, z −113..−123 |
| L3 | 51 | the same as L2, plus the west balcony x 87..95, z −120..−130 (the blockout's railed overhang, ref1) |

**Clearances:**
- Everything in the core stacks at 24-stud intervals (clearance ≥ 21.6).
- **L1 cage:** on L1, under ML15 and the low end of G2, the clearance drops to 10 (below 08's 11). That pocket is closed by KW grille panels from Y 3 to 13:
  - W: x 103, z −100..−108.6;
  - N: z −108.6, x 103..130.2;
  - E: x 130.2, z −90..−108.6.
- **G1** is entered only from its foot at x 103.
- **L3:** a guard closes band A's mouth at x 103, because nothing continues above.

**Bracing:**
- **Substructure X** on all four faces in two tiers (Y 3..−21 and −21..−45). Members 0.9 × 0.9, gusset plates 0.12, a 2.4-dia centre disc with 8 bolts.
- **Above L1:** X on the north, east and south faces in every band (3..27, 27..51, 51..73), set in the column plane. The south-face braces frame the stair core behind them, like ref1's side stair. Rails on braced faces are inset to E − 1.0.
- **West face:** open above Y 3, for the bridge, the catwalk and the balcony.

**Lenses (07):**
- Four `LensWarm` lenses (1.2 × 0.6 in 1.5 × 0.9 × 0.4 housings) under L2 at (102, 24.85, −119), (115, 24.85, −124), (128, 24.85, −124) and (128, 24.85, −114).
- The same four under L3 at Y 48.85.
- Two KF pole floods (pole 0.4 dia × 8, 24 sides) on the L3 balcony at (89, 51, −121) and (89, 51, −129), as in ref3.

### 4.8 Columns and trusses

| Kit | Section | Use |
|---|---|---|
| C3 | 3.0 box, 0.10 × 2 bevel; collars 3.6 × 3.6 × 0.4 every 24 (Y −21, −45, −69) | deck |
| C2 | 2.0 box, 0.08 × 2 bevel; collars 2.5 × 2.5 × 0.3 | bridges, landings, balcony |
| Tower | 5.0 box with two 0.10-deep panel grooves per face and bolted splice plates at each level | gantry |
| KT deck | Pratt 4.0 deep; chords 0.8; verticals 0.5 at 5.0 panels; diagonals 0.4 | deck, tower girders |
| KT bridge | Pratt 2.5 deep (3.0 under WB and CW); chords 0.6; panels 2.5 | everything else |

Every column ends at Y −90, through the abyss plane and into the fog. Nothing gets a visible footing.

## 5. Route graph

| Node | T | Connects to (by) | Notes |
|---|---|---|---|
| Balcony | 11 | deck (BS, 8 risers) | spawn and exit; two-way |
| Deck | 3 | BS, CB1, WS, GB-N, TB, VB | the hub |
| CB1 → CS1 → CL | 3 → 15 | deck; CS2; WB | CL is the Y-15 hub |
| CS2 → CB2 → terrace (03) | 15 → 27 | CW | |
| WS → WL → WB | 3 → 15 | deck; CL; penny ledge (05) | |
| CW | 27 | terrace; tower L2 | level |
| GB-N → GB-E → L1 | 3 | tower stairs | |
| L1 ↔ L2 ↔ L3 | 3 / 27 / 51 | G1–G4 via ML15 / ML39 | L3 and its balcony are a lookout dead end |
| TB → turntable (04) → driveway | 3 → 40 | | dead end at the tunnel |
| VB → VL → VS → vault (05) | 3 → −1 | | dead end |

```
                    [TERRACE 27 (03)]═══════ CW 27 ═══════[L2 27]─G3▲─ML39─G4▲─[L3 51 + balcony]
                           ║ CB2 27                        G2▼
                        CS2 ▲                            ML15
[LEDGE 15]═══════ WB 15 ═══[CL 15]                         G1▼
                  ║          ▲ CS1                       [L1 3]
               [WL 15]       ║                             ║ GB-E
              WS ▲          [CB1 3]                         ║ GB-N
                 ╚════════[ TRAINING DECK 3 ]══════════════╝
                       BS ▲    ║ TB              ║ VB
                  [BALCONY 11]  [TURNTABLE 3 (04)]─driveway→40   [VL 3]─VS▼─[VAULT −1 (05)]
```

- **Loops:**
  - West loop (about 210 studs): deck → WS → WB → CL → CS1 → deck.
  - Grand loop (about 560 studs): deck → causeway → terrace → CW → tower → GB → deck.
- All links are two-way; there are no designed drops.
- Record every change to this table here, so decoration never turns a route into a perch ([Route choices with distinct costs and information](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Route%20choices%20with%20distinct%20costs%20and%20information.md)).

## 6. The modular kit

Following [Reusable world kits with controlled local variation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reusable%20world%20kits%20with%20controlled%20local%20variation.md) and [Modular kits and playable clearances](../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md), each kit piece is one generator in `kit_steel.py`: a fixed contract plus a short list of allowed variations.

| Kit | Builds | Fixed | May vary |
|---|---|---|---|
| KP | grooved plate field | top = T; groove 0.15 × 0.04; slab 0.40 | module (8.25 × 8, 8.25 × 7.35 running bond, 5 × 5, 4 × 8); UV offset in quarter tiles; 90° UV turns |
| KG | grate panel | frame top T, sheet top T − 0.08 | size; zone (never the mat) |
| KE | kerb/fascia with dash recesses | E − 0.05..E + 0.45 | dash class |
| KR | railing: straight, raked (stairs, driveway), arc (turntable, 04) | profile 7.1; height 3.50 | length (posts re-spaced evenly); dash host: kerb, fascia or kick plate (05 asks for kick plate) |
| KS | flight | 1.0 / 1.6; 32.005°; flush top step | risers 4–12; width |
| KN | newel | 0.9 × 0.9 × 4.6 | lamp-box variant |
| KT, KC, KX, KO | truss, column, X-brace bay, corbel | sections 4.8 | length, height, head |
| KF | flood head, lamp head, lens housing | lens recess 0.08 | aim; pole or bracket |
| KY | ladder tray + cables | 1.2 × 0.4; brackets every 4 | path; 3–6 cables |
| KH, KW, KJ | hatch, grille panel, joint cover | sizes in 7 | length |
| KD | LED dash | 0.6 × 0.18, 0.10 proud, 0.05 recess (07) | rhythm class |

Variation is seeded with `crc32(piece_id)`, so rebuilds are identical. UV turns never apply to `SteelBrushed` (its grain follows the member axis). Heights, widths, the rail profile, the riser/tread, the grooves and every offset in section 11 never vary.

Joins are grooved seams or KJ covers, and world-space UVs keep texture scale continuous ([Modular joins without shading or texture discontinuities](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)). Build and render a test pocket (deck corner, bridge mouth, flight, landing, 90° rail corner) before the full build (V9).

## 7. Detail specifications

### 7.1 Railing profile (KR)

| Part | Section | Position |
|---|---|---|
| Post | 0.24 square tube, 0.03 chamfer | centred on E + 0.20; ≤ 4.0 apart, n = ceil(L/4) even bays; a post at every corner |
| Base plate | 0.50 × 0.50 × 0.12 | kerb top − 0.05..+ 0.07. Long bridges use side cleats on the fascia instead (saves triangles) |
| Top rail | rounded rectangle 0.30 × 0.22, corner radius 0.07, 16-sided profile, smooth | top **T + 3.50** |
| Mid rail | 0.16 square tube | centre T + 1.85 |
| Kick plate | flat bar 0.06 × 0.45 on the post line | bottom 0.08 above the kerb |
| Bends and ends | corner bends at radius 0.40 (6 segments); the top rail returns down into the end posts (radius 0.30) | no open tube ends; a 0.06 gap to columns and newels |

- **On stairs:** posts are vertical, one per two treads (3.2). The rails run parallel to the pitch, 3.50 and 1.85 vertically above the nosing line, and the stringer replaces the kick plate.
- **Material:** `SteelBrushed` `#4A5059`.
- **Bolts:** modelled on rail bases within 15 studs of spawn and the causeway only.

### 7.2 Stair flight (KS)

- **Treads:** `SteelPlate`, 0.10 thick and 1.70 deep. The extra 0.10 tucks behind the next nosing, so there is no see-through slit from above.
- **Nosings:** `SteelBrushed` bars 0.14 × 0.18, top **0.05 above** the tread top. The tread penetrates the bar by 0.04.
- **Stringers:** box section 0.30 wide × 1.40 deep, 0.06 × 2 bevel, top edge 0.30 above the nosing line. Treads penetrate them by 0.05.
- **Ends:**
  - Bottom: cut plumb onto a 0.12 shoe plate set −0.05 into the floor.
  - Top: hung from the upper fascia on a 0.4 × 1.4 hanger with 4 modelled bolts.
- **Spine beams:** 0.6 × 0.9 under every flight wider than 10, one per 10 studs of width.
- **Newels:** inner face 0.06 outboard of the stringer's inner face. Each has a `SteelBrushed` cap and one dash on the stair-facing side.
- **Dashes:** on the stringer outer faces, every second tread.

### 7.3 Grating (KG)

- **Frame:** `SteelPlate`, 0.30 wide, T − 0.40..T.
- **Sheet:** `SteelGrate`, from T − 0.08 down to T − 0.14, tucked 0.10 under the frame.
- **Bearing bars:** `SteelBeam`, 0.08 × 0.40, every 1.0, from T − 0.12 down.
- **Alpha:** holes 0.16 diameter on a 0.30 staggered pitch (about 26 % open), tiling every 4 studs, binary alpha with 4 px edge dilation ([UV padding that survives distant views](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/UV%20padding%20that%20survives%20distant%20views.md)), `AlphaMode = Transparency`.
- **Where:** the junction strip, the GB and CW centre strips, the VB centre and the tower L2/L3 perimeter strips (2.5 wide). Never on the mat or the balcony. ≤ 1,600 sq studs.
- **Transparency risk:** grates sit over waterfalls and beams, so test their sorting ([Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)). The fallback for far grates is `AlphaMode = Overlay`.
- **Collision:** always solid.

### 7.4 LED dashes (KD; look owned by 07 §6)

Neon `#38D2FF` (`LEDCyan`). Each dash has a 0.60 × 0.18 face and is 0.17 deep, set in a 0.66 × 0.24 × 0.05 recess: its front stands 0.10 proud and its back sits 0.02 behind the recess floor.

| Class | Where | Rhythm | Transparency |
|---|---|---|---|
| Causeway | CB1, CL, CB2 fascia | 2.4 | 0.10 |
| Deck | deck and balcony kerbs (inner face); wing, WB, TB, VB, VL fascia | 3.2 | 0.20 |
| Stairs | every stringer outer face | 3.2 | 0.15 |
| Gantry | tower levels, GB, CW | 4.0 | 0.25 |

About 560 dashes in total, merged into one MeshPart per class and zone (about 10), so 07 can set Transparency per part.

### 7.5 Seams, bolts, scuffs

- **Seams** are geometry (the KP grooves). The textures carry no panel lines, so nothing repeats visibly.
- **Modelled bolts:** at most **600** hex heads (0.16 across the flats, 0.07 tall, 16 triangles), only on tower collars, X-brace discs and gussets, stair hangers, and rail bases near spawn and the causeway. Every other bolt lives in the normal maps.
- **Scuffs** are low-frequency, in `SteelPlate` ([Roughness variation at the scale of the material](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)). The worn-path read comes from geometry: brushed nosings and kerb tops catch light where feet go.

### 7.6 Cable trays (KY)

- **Tray:** ladder type, 1.2 wide, side rails 0.08 × 0.40, rungs every 0.75. It hangs on brackets every 4, top 1.2 below T, on fascia or stringer outer faces only.
- **Cables:** 3–6 per tray, 0.18–0.32 diameter, `RubberBlack`, 16 sides (facet error under 0.01; the 24-side rule applies from 0.4 up), sagging 0.08 between brackets.
- **Routes:**
  1. junction strip → under CB1 → CS1's west stringer → CL → CS2 → CB2's west fascia → the terrace edge, where 03 takes over;
  2. tower L2 → under CW → the terrace's east edge.

### 7.7 Tower fixtures

- **Lamp heads:** chamfered boxes (0.12 × 2 bevel), with the lens discs 0.08 inside their cups.
- **Under-level lenses:** lens face 0.08 inside the housing lip.
- **KF twin flood:** a yoke and two 1.20 × 0.90 × 0.80 housings, each with 6 rear fins and a 1.0 × 0.7 lens recessed 0.08.
- **X-brace centre discs:** 24 segments, so they read round.

## 8. Headless Blender technique

### 8.1 Files and commands

Everything lives in `Blender/Batcave322/Structure/` (master rule 1; 03 and 05 already point here).

| Path | Job |
|---|---|
| `kit_steel.py` | the kit generators (section 6) |
| `scripts/b322_common.py` | a **copy** of `Blender/Training315/scripts/t315.py`: Acc accumulators that split at 9,800 tris, bevelled box, cyl, uv_world, finalize, export_fbx. `finalize` gains the WN + triangulate steps (8.3) |
| `scripts/struct_layout.json` | **the single source of truth**: every piece in sections 4–5 (id, kind, footprint, T, n risers, openings, rail edges, guard height, dash class), seeded from the lead's `blockout_layout.json` |
| `scripts/build_struct.py` | layout → geometry, collision, anchors, manifest, FBX (`mode=block` re-renders a blockout) |
| `scripts/tex_struct.py` | the PIL PBR maps, after `HoJ187/pbr_gen.py` |
| `scripts/truth_struct.py` | a copy of `Metro186/tools/fbx_truth.py` with its glob pointed at `Structure/out` (the original is hard-wired to `Metro186/import`) |
| `scripts/render_struct.py` | the previews (section 13) |
| `scripts/check_struct.py` | plain Python checks on the layout and collision JSON (section 15) |

```
set B="C:/Program Files/Blender Foundation/Blender 4.4/blender.exe"
python Structure/scripts/tex_struct.py
%B% -b --factory-startup --python Structure/scripts/build_struct.py -- mode=detail
%B% -b --factory-startup --python Blender/HoJ187/zfight_check.py -- Structure/out/B322_Struct.fbx out=Structure/out/zfight_report.json
%B% -b --factory-startup --python Structure/scripts/truth_struct.py
%B% -b --factory-startup --python Structure/scripts/render_struct.py
python Structure/scripts/check_struct.py
```

Never use the live Blender MCP and never touch Studio (master rules 1–2).

### 8.2 Generator-level instancing

- Each kit piece is built once per parameter tuple, as local-space numpy arrays (verts, faces, per-face material).
- Every placement transforms a cached copy by a 4 × 4 matrix into the right accumulator. UVs are recomputed in world space after the transform, so identical geometry gets varied texture placement for free.
- Blender never holds thousands of objects, so the build reruns in minutes after every layout edit. No Studio-side mesh instancing in v1.

### 8.3 Bevels and normals (separate choices)

Bevel width is a silhouette decision, baked into the generated geometry ([Bevel width and weighted normals as separate choices](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)).

| Edge class | Width × segments | Used on |
|---|---|---|
| Plate | 0.04 × 1 | plate fields, treads, hatches, kerb tops |
| Light steel | 0.03 × 1 | posts, mid rails, bars, tray rails |
| Stringer/brace | 0.06 × 2 | stringers, X members, girders |
| Heavy steel | 0.10 × 2 (heads 0.12) | columns, chords, heads |
| Thin plate | 0.015 × 1 | gussets, corbels, kick plates, hangers |

**finalize order:**
1. Smooth by angle 35°.
2. Weighted Normal: `FACE_AREA`, weight 50, keep sharp, thresh 0.01.
3. Triangulate (`BEAUTY` / `BEAUTY`, keep normals).
4. Export with `mesh_smooth_type='FACE'`, `axis_forward='-Z'`, `axis_up='Y'`, `path_mode='COPY'`, `embed_textures=True`.

**Other rules:**
- The manifest records `"shading": "bevel-geo|smooth35|WN50|tri-beauty"` per object ([Triangulation as a controlled export decision](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Triangulation%20as%20a%20controlled%20export%20decision.md)).
- **Curves:** anything 0.4 diameter or more gets ≥ 24 sides ([Smooth shading cannot repair a faceted silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md)).
- **Normals:** every piece is a closed solid. `finalize` runs `bmesh.ops.recalc_face_normals` and **counts** the faces it flipped; the count must be 0, or the generator has a winding bug ([Separating reversed faces from broken custom normals](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Separating%20reversed%20faces%20from%20broken%20custom%20normals.md)). Previews render with `use_backface_culling = True`.

### 8.4 Joining by material and naming

- **Accumulators:** keyed `(Thing, Material)`. Each one splits automatically at 9,800 tris into `_01`, `_02`, and so on.
- **Object names:** `B322_Struct_<Thing>_<Material>[_NN]`, where Thing is CamelCase with no underscores. Names never change after the first import (code finds objects by name).

| Thing | Materials |
|---|---|
| `DeckMat` | SteelPlateMat |
| `DeckField` | SteelPlate, SteelBrushed |
| `DeckTrim` | PaintAmber |
| `DeckFrame`, `DeckSub` | SteelBeam |
| `DeckMasts` | SteelBrushed, LensWarm |
| `Balcony`, `Causeway`, `Wing`, `WestBridge`, `GantryBridge`, `Catwalk`, `BayBridges`, `VaultEntry` | SteelPlate, SteelBeam, SteelBrushed |
| `TowerFrame` | SteelBeam |
| `TowerDecks`, `TowerStairs`, `TowerRoof` | SteelPlate |
| `TowerLamps` | LensWarm, SteelBeam |
| `Railings` | SteelBrushed |
| `Grates` | SteelGrate |
| `LED<Class><Zone>` | LEDCyan |
| `Trays` | SteelBeam |
| `Cables` | RubberBlack |

- Target **≤ 75 MeshParts**, each **< 10,000 tris**.
- **Pivots:** map pieces export in world (local-map) position. `truth.json` carries the true sizes, and the integrator applies the per-mesh 180° yaw ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md), [Pivots and true dimensions through the importer](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Pivots%20and%20true%20dimensions%20through%20the%20importer.md)).
- The kit also exposes base-centre pivots for 03 and 05.

## 9. Materials

One 1024² PBR set per key (colour, normal, roughness, metalness), generated procedurally in PIL. There is no lighting in the base colour ([Keeping lighting out of the base-color map](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md)) and no text, numbers or logos anywhere (master rule 8).

| Key | Tile (studs) | Base colour | Roughness | Metal | Notes |
|---|---|---|---|---|---|
| `SteelPlate` | 8 | `#22262D`, ±3 % mill-scale mottling; scuffs `#3A3F47` on 6 % | 0.62; scuffs 0.45; grime 0.80 | 0.55; scuffs 0.90 | normal: faint hammer texture only |
| `SteelPlateMat` | 8 | `#30353D` (08), scuffs halved | 0.60–0.75 | 0.6 | clean zone only |
| `SteelGrate` | 4 | `#2B3038` | 0.50 | 0.80 | binary-alpha holes; bevelled hole rims in the normal map |
| `SteelBeam` | 4 | gunmetal paint `#22262D`; chips `#4A5059` on 2 %; downward grime streaks | 0.55; chips 0.35 | 0.15; chips 0.90 | [Dust over metal](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Dust%20over%20metal%20without%20turning%20everything%20metallic.md) |
| `SteelBrushed` | 4, grain along U = member axis | `#4A5059` | 0.32, ± 0.06 streaks | 0.92 | rails, nosings, inlays, caps |
| `LEDCyan` | — | `#38D2FF` | — | — | Roblox Neon |
| `LensWarm` | — | `#FFE7C7` | — | — | Roblox Neon; 07 tunes it |
| `PaintAmber` | — | `#C98B2B` | 0.70 | 0 | SmoothPlastic |
| `RubberBlack` | master key | | | | cables |

- **Edge highlights** (master: Steel edge `#8A939E`, not paint) come from the bevels catching light on metallic steel. No curvature bake.
- **Budget:** 5 texture sets, shared with 03, 04 and 05 under the same keys. If the FBX passes 45 MB, split it into `B322_Struct_A` (everything but the tower) and `B322_Struct_B` (the tower).

## 10. Collision

### 10.1 Format

`Structure/out/collision.json` uses 08's format: `{"space": "Batcave local; add MapOffset", "boxes": [{name, centre, size, ry, pitch, kind, material}]}`.
- `kind` ∈ floor, ramp, guard, block; `material` is "Metal".
- Rotation: `CFrame.new(c) * CFrame.Angles(0, rad(ry), 0) * CFrame.Angles(rad(pitch), 0, 0)`. A positive pitch raises the local −Z end, so ry 0 rises north, 180 south, −90 east and 90 west.
- Visual MeshParts are CanCollide, CanTouch and CanQuery false ([Collision proxies that respect visible openings](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md), [Physics collision fidelity as a contract](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Physics%20collision%20fidelity%20as%20a%20contract.md)).

### 10.2 Floors

- Thickness 2, top = T.
- Boxes that meet have equal tops and **overlap by 0.5**: the generator extends each joint edge by 0.25. Free edges are exact.
- **Each flight's flush top step** is its own floor box, the width of the flight, so no invisible floor sticks out beside a stair head.

| Name | Centre | Size |
|---|---|---|
| Deck_Main (08) | (0, 2, 35) | (140, 2, 100) |
| Balcony / Balcony_Body (block) | (0, 10, 76) / (0, 6.25, 73.5) | (44, 2, 28) / (44, 6.5, 23) |
| Causeway_CB1 / CL / CB2 | (0, 2, −22.5) / (0, 14, −61.6) / (0, 26, −100.6) | (36, 2, 15) / (36, 2, 24.8) / (36, 2, 14.8) |
| West_WL (with top step) / WB | (−48, 14, −44.8) / (−56.5, 14, −62) | (14, 2, 24.4) / (77, 2, 10) |
| Gantry_GBN / GBE | (56, 2, −57.65) / (72.5, 2, −106) | (12.6, 2, 85.3) / (45, 2, 12.6) |
| Catwalk_CW | (70, 26, −118) | (50, 2, 10) |
| Bay_TB / Bay_VB | (79.5, 2, 15) / (75, 2, 69) | (19, 2, 14) / (10, 2, 14) |
| Vault_VL (solid plinth) | (88, 1, 67) | (16, 4, 18) |
| Tower_L1 | (115, 2, −110) | (40, 2, 40) |
| Tower_L2 / L3 main | (115, 26 / 50, −119.3) | (40, 2, 21.4) |
| Tower_L2 / L3 west landing | (99, 26 / 50, −99.3) | (8, 2, 18.6) |
| Tower_L3 balcony | (91, 50, −125) | (8, 2, 10) |
| Tower_ML15 / ML39 | (126.2, 14 / 38, −99.6) | (8, 2, 18) |

### 10.3 Ramps (08 §6.1 rule)

**Rule:** the top plane runs **0.05 below the nosing line**, and the box is 1.0 thick. For n risers with the first riser at run distance s = 0 above floor Y0:
- the top edge runs from (s −1.6, Y0 − 0.05) to (s 1.6(n − 1), Y0 + n − 0.05);
- its length is **L = 1.8868 n**;
- the centre is at **s = 0.8n − 1.335, Y = Y0 + n/2 − 0.474**.

Both ends sit 0.05 under the adjoining floor top. The pitched end faces put the box about 0.5 under each neighbour automatically.

| Name | Centre | Size (w, 1, L) | ry | pitch |
|---|---|---|---|---|
| Causeway_CS1 | (0, 8.526, −38.265) | (23.4, 1, 22.642) | 0 | 32.005 |
| Causeway_CS2 | (0, 20.526, −82.265) | (23.4, 1, 22.642) | 0 | 32.005 |
| Balcony_BS | (0, 6.526, 54.265) | (23.4, 1, 15.094) | 180 | 32.005 |
| West_WS | (−48, 8.526, −23.265) | (13.4, 1, 22.642) | 0 | 32.005 |
| Vault_VS | (100.535, 0.526, 69) | (12.0, 1, 7.547) | 90 | 32.005 |
| Tower_G1 / G3 | (111.265, 8.526 / 32.526, −94.9) | (8.0, 1, 22.642) | −90 | 32.005 |
| Tower_G2 / G4 | (113.935, 20.526 / 44.526, −104.3) | (8.0, 1, 22.642) | 90 | 32.005 |

**Worked check (CS1):** the top-edge midpoint is (s 8.0, Y 8.95). Adding half the length along the slope (11.32 × (0.848, 0.530)) gives s 17.6 (z −47.6) at Y 14.95: 0.05 under the top step.

### 10.4 Guards and blocks

**Guards** are 0.4 thick, with their inner face at E + 0.05 (the railing's inner plane). Heights follow 3.1.
- **On stairs:** pitched like the ramp, local height 4.82 (from 1.0 below the ramp top to 4.5 vertically above it).
- **At mouths:** guards turn the corner and overlap the bridge guards by 0.5. No gap is wider than 0.2 (08 §5.1).

**Blocks:**
- tower columns (5.0 square, from L1 to the roof);
- the L1 cage: W (103, 8, −104.3) size (0.4, 10, 8.6); N (116.6, 8, −108.6) size (27.2, 10, 0.4); E (130.2, 8, −99.3) size (0.4, 10, 18.6);
- pole floods (0.6 × 8);
- corner masts.

X-braces sit outside the rails and get no collision (08 §6.2). **No guard stands in open air without a visible railing**, and no edge is left unguarded.

## 11. No z-fighting

Target: **0 ZFIGHT, 0 NEAR** from `zfight_check.py` (ZFIGHT is a gap < 0.02; NEAR is 0.02–0.0395). Run it on the Structure FBX alone, then merged with 03, 04 and 05.

| Pair | How it is avoided |
|---|---|
| Plate vs plate | one grooved slab per piece, so plates never stack |
| Grate sheet vs frame | sheet top T − 0.08; frame top T |
| Inlays and trim vs plates | they abut at grooves with the same top, never overlapping in plan |
| Floor inlays (08) | they float ≥ 0.06 |
| Kerb vs slab | the kerb penetrates the slab by 0.05 |
| Dash vs recess | front 0.10 proud; back 0.02 behind the recess floor; sides 0.03 clear |
| Lens vs housing | lens face 0.08 inside the lip |
| Nosing vs tread | nosing top + 0.05; the tread penetrates the bar |
| Base plate vs kerb | base plate −0.05..+0.07 |
| Joint cover | T − 0.05..T + 0.06 over both plates |
| Column vs deck | collar ring −0.05..+0.25; the slab is notched 0.06 around the column |
| Chord vs beam zone | the top chord penetrates by 0.10 |
| Newel vs stringer | newel inner face 0.06 outboard |
| Rail end vs column | 0.06 gap |

## 12. Budget (structures ≤ 180k triangles)

| Group | Tris |
|---|---|
| Deck: plates, bands, junction, kerbs, inlays, trim, hatches, masts | 14k |
| Deck substructure | 12k |
| Spawn balcony + BS | 9k |
| Causeway: CB1, CS1, CL, CS2, CB2, supports | 18k |
| West: WS, WL, WB | 14k |
| Gantry bridges + catwalk | 14k |
| TB, VB, VL, VS | 7k |
| Gantry Tower | 40k |
| Railings | 20k |
| Grates | 4k |
| LED dashes (≈ 560 × 12) | 7k |
| Bolts (≤ 600 × 16) | 10k |
| Trays and cables | 5k |
| Reserve | 6k |
| **Total** | **180k** |

Also: ≤ 75 MeshParts, 5 texture sets, 0 Light objects, about 220 collision Parts. The integrator sets RenderFidelity `Precise` on `Railings` and `LED*` at import, but only if the distance test shows automatic LOD thinning them ([Distance simplification that protects the silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Distance%20simplification%20that%20protects%20the%20silhouette.md)). Never at runtime (master rule 10).

## 13. Previews

`render_struct.py` renders every view as Eevee (backface culling on, stand-ins for 07's key lights) and as flat grey clay `#5A5F66` (silhouettes), to `Structure/out/prev_<id>_{lit,clay}.png` at 1600 × 900, vertical FOV 70.

| ID | Camera → target | Compare with | Looking for |
|---|---|---|---|
| V1 Spawn | (0, 16.5, 72) → the master §15 spawn aim | ref4 | stair bands and dash lines lead to the screen; nothing opaque crosses the 3.3 line |
| V2 East | (65, 8.5, 0) → (180, 22, 52) | ref3 | TB, the deck's floating east edge, the gantry base X |
| V3 West | (−65, 8.5, 20) → (−54, 24, −110) | ref1 | WS, WB, the penny clear; the gantry cut by the right edge |
| V4 Vault | (90, 8.5, 60) → (120, 5, 112) | ref2 | the VL foreground rail; VS dropping away on the left |
| V5 Causeway foot | (0, 8.5, −18) → (0, 30, −110) | ref1 centre | stringers, newels, the dash rhythm |
| V6 Landing | (0, 20.5, −62) → north, then west along WB | — | the Y-15 hub reads as a crossroads |
| V7 Gantry L3 | (115, 56.5, −120) → (0, 10, 30) | 07 view F | every route traceable by its dashes |
| V8 Underside | (−80, −5, 30) → (0, 0, 30) | — | the deck's floating west edge; the truss underside; no holes |
| V9 Kit pocket | 6-stud close-ups: rail corner, stair head, grate over truss, X-brace disc, lamp-head underside, dash recess | — | bevels and gaps; faceting fails |
| V10 Plan | orthographic from Y 300, coloured from collision.json | blockout_layout.json | footprints and route graph match |
| V11 Grazing | a 20 × 20 deck patch, light swept through 3 positions | — | groove highlight continuity; no sparkle |

V1–V4 also get side-by-side reference composites (`prev_cmp_<ref>_<id>.png`). Write an honest `Structure/out/SELF_GRADE.md` ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md), [Asset acceptance when documentation and previews disagree](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Asset%20acceptance%20when%20documentation%20and%20previews%20disagree.md)).

## 14. Deliverables

`Structure/out/`: `B322_Struct.fbx` (or `_A`/`_B`) and `.blend`; `manifest.json` (object, tris, size, key, Roblox material, shading contract); `collision.json` and `collision_notes.md`; `anchors.json` (lens, carrier and lamp-box points for 07); `truth.json`, `zfight_report.json`, `check_report.txt`; previews and `SELF_GRADE.md`. Receipts go to `Blender/Batcave322/out/RECEIPTS.md`.

## 15. Acceptance checklist

Each item names its evidence. "Checked" means the evidence file exists in `Structure/out/`.

**Layout**
1. Every piece in `struct_layout.json` matches sections 4.1–4.7 to ± 0.01, and matches `blockout_layout.json` wherever this chapter does not state a NEW value (`check_report.txt`).
2. Every flight measures riser 1.000 ± 0.005 and tread 1.600 ± 0.005 from the generated nosings, has ≤ 12 risers, and has a flush top step.
3. Clear widths: main ≥ 12, secondary ≥ 8. Landing depths are at least the widest flight they serve.
4. Headroom ≥ 10 and jump clearance ≥ 11 over every off-deck walk sample (1-stud grid). The only exception is the caged L1 pocket, which is unwalkable.
5. The mat (x −66..66, z 0..48) carries only `DeckMat` and the inlays. Nothing else crosses Y 3.000 there.
6. No opaque steel crosses the spawn sight line in 3.3 (sampled every 1 stud).
7. All interface lines in 1.2 hold to ± 0.01, and each has its joint cover.

**Mesh**
8. 0 ZFIGHT and 0 NEAR, alone and merged with every neighbour FBX that exists.
9. 0 faces flipped on recalculation; previews have culling on; V8 and V7 show no back-face holes.
10. ≤ 180,000 tris; no object ≥ 10,000; ≤ 75 MeshParts; every name follows 8.4.
11. Curves of 0.4 or more in diameter have ≥ 24 sides. A reviewer zooms into V9, fails any faceting, and signs `SELF_GRADE.md`.
12. Only the keys from section 9 are used, with 5 texture sets. Every PNG passes the moderation check (no text, numbers or logos).

**Collision**
13. Floors overlap by 0.5 with equal tops. Ramps sit 0.05 under the nosing line and 0..0.05 under the adjoining floors (`check_struct.py` reproduces 10.3).
14. Every free walk edge has a guard of the right height (3.1) behind a visible railing. Mouth gaps are ≤ 0.2.
15. A walk graph built from floor and ramp adjacency reaches every node in section 5 from `Deck_Main`, and contains both loops.
16. In Studio (integrator, Edit mode), 08's hole/lip, edge, headroom and opening sweeps return 0 / 0 / 0 / 0 for every zone in this chapter.

**Look**
17. V1 against ref4: the stairs and dash lines lead to the screen, and the screen is centred and unobstructed. V2 against ref3, V3 against ref1 and V4 against ref2 show the steel in the blockout's places. The composites are filed.
18. The tower carries ref1's grammar: stepped heads with downlights, a railed level with corbels, X-bracing with centre discs, the stair core visible behind the south braces.
19. The deck reads as floating on its west and east edges in V2 and V8.
20. Grates read as perforated at 10 studs, do not shimmer at 60, and show no sorting artefacts against the waterfall beams.

**Play** (lead and owner; no helper starts Play)
21. Walk every route in section 5 forward, diagonally and sideways, with one dash every 20 studs and one jump at each landing. Log "no snag", or the first obstructing feature.
22. The owner says the steel is spot on.

Also read: [Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md) · [Camera space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md) · [World acceptance routes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
