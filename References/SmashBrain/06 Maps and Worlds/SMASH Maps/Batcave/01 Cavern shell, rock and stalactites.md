---
title: "Batcave 322 - 01 Cavern shell, rock and stalactites"
tags: [maps, batcave, training-grounds, brief, blender, rock, stalactites, shell]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# 01 Cavern shell, rock and stalactites

Related: [Batcave 322 - master brief](00%20Batcave%20322%20-%20master%20brief.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md) · [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md) · [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

This chapter is the Shell builder's brief: everything made of rock, and the headless Blender method that builds it.

**Coordinates** use the master's local system: X east, Y up, **-Z north**, deck top Y 3, 1 stud = 1 Blender unit (Blender X = x, Y = -z, Z = y). When this chapter and the master disagree, the master wins. **Every number lives in one data file**, `Blender/Batcave322/Shell/shell_layout.json`; scripts never hard-code coordinates.

## 1. Intent

The rock is the cathedral: **enormous, old, wet, layered and dark, with depth**, never a flat black box. It has three jobs:

1. **Frame the four sight lines** (master 4.1) so each reads like its reference.
2. **Hold the darkness.** Deep pockets, an undercut abyss and receding strata give "darkness that has depth" for haze and light (chapter 07) to carve.
3. **Carry the stalactites**: hundreds, at four scales, in clusters that look grown, not scattered.

Owner rules on every rock surface: smooth and sculpted, **never faceted** (rocks are named in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)), not blocky, no void, no blinding white.

## 2. What we take from the references (receipts)

Open all four images before modelling and before every review.

| Ref | Region | Observation | Our element |
|---|---|---|---|
| ref1 | top-left | A heavy overhang; the falls pour from **under** it | West Brow |
| ref1 | top | One dark "fist" of ceiling, angular planes, ink-like cracks | Vault, Causeway Rib, fracture facets |
| ref1 | centre | Computer recessed between massive shoulders, rock dropping into darkness below | Alcove, shoulders, Terrace Bluff |
| ref1, ref4 | bottom corners | Jagged dark shards, cool light on their edges | FL/FR, stalagmites |
| ref3 | top band | Slender stalactites (length 4-6 × width) in irregular clusters, **in front of** the tunnel arc | East Brow giants |
| ref3 | centre | Twisted, ropy column, narrow waist, root flare into the ceiling, wet glints | Central Column, East Buttress |
| ref2 | back walls | Rock right behind the steel, vertically streaked | Annex walls |

Write one line per element into `Blender/Batcave322/out/RECEIPTS.md`, for example:

`ref3 | centre third | twisted column, waist ≈ 0.4 × top flare, ropy flutes, wet glints | B322_Shell_Column_RockWet at (54, -95..140, -70)`

Telltale's ink outlines become **crisp fracture planes and strata lips that catch light**. Copy no watermark, text or artwork.

## 3. Layout

### 3.1 Envelope and wall line

Envelope: X -200..200, Z -190..150; basin floor Y -100, water Y -85 (chapter 06); vault from Y 110 at the walls to about 170.

The **wall line** is the plan outline of the rock face at Y 40, a closed loop listed clockwise from above, in (x, z):

- **South and west:** S0 (0, 146), the UV wrap seam, hidden behind the exit portal · (-60, 148) · (-120, 140) · (-170, 110) · (-192, 60) · (-196, 10) · (-197, -45) · **FG3 slot** (-197, -60), for fall W3, crest (-190, 110, -60) · (-188, -95).
- **North-west:** **FG1 slot** (-183, -121), for W1, crest (-175, 120, -120) · (-168, -150) · **FG2 slot** (-152, -168), for W2, crest (-150, 128, -160) · (-125, -178).
- **North:** west shoulder (-100, -172) → (-95, -120) → (-50, -118) · **alcove** (-50, -158) → (50, -158) · short east shoulder (50, -118) → (72, -120) → (76, -170) · (110, -182) · (150, -180).
- **East:** (172, -150) · **FG4 slot** (167, -95), for W4, crest (160, 95, -95) · (176, -78) · (190, -60) · **tunnel socket** (192, -35), axis Y 40, z -35, mouth plane x 190 · (194, 0) · **East Buttress** bulge (192, 18) → (166, 30) → (180, 46).
- **Annex, then back to S0:** (156, 52) · (156, 126) · (76, 126) · (70, 140).

**The east shoulder is short on purpose.** From Spawn the column (4.1) sits at bearings 17-25° right; a shoulder running on to x 95 would put it dark against dark. Stepping the wall back to z -170 puts 250+ studs of haze behind it ([Atmospheric depth without erasing navigation cues](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Atmospheric%20depth%20without%20erasing%20navigation%20cues.md)).

### 3.2 Special wall features

**Alcove** (the Bat-Computer's recess): opening x -50..50 between the jambs, back face at z -158 ±2, crown an irregular pointed arch from Y 70 at the jambs to Y 96 at x 0. The Terrace Bluff (4.4) is its rock floor.

**Falls grottos FG1-FG4**, all RockWet: slots 36, 28, 24 and 20 wide for W1-W4 (or chapter 06's width + 6), from crest − 4 to crest + 16, 10 deep. A chute groove 4-6 deep runs from each crest to the waterline behind the curtain, and a ledge at crest − 1.0 receives chapter 06's lip mesh.

**Tunnel socket:** a hole of radius **45** around the tunnel axis for x ≥ 186. Chapter 04's ring spans radii 34-46, so the open edge hides inside the ring's wall. **Never cap it**: a cap would block the tube. A rock collar (r 45-60, x 182..194) wraps and intersects the ring, never parallel to it within 0.05.

**Vault annex**, a side chamber carved under the south-east rock mass: walls at x 156 and z 126 (6 studs outside the vault footprint), lid underside at Y 48-56, a brow along z 50 and x 76 at Y 50-62 climbing steeply to the vault, and a rock bench at **Y 2.0** over x 76..156, z 50..126. Its walls use **vertical flowstone drapery** (flutes 1-2.5 deep, every 3-6 studs), the ref2 streaks, instead of horizontal strata.

### 3.3 Wall profile and abyss

Above and below Y 40 the face is offset along its inward plan normal by **o(y)** (positive = into the cave): -8 at Y -90, -4 at -40, -1 at 0, 0 at 40, +10 at 100. Walls meet the vault in a rounded cove of radius 15-25. Slots and the socket stay vertical (o = 0) within 6 studs of their edges.

**The undercut is the eerie part:** from any deck edge the walls fall away *beneath* you into haze. Below the water they reach the **basin** at Y -100, the closed bottom of the air volume: never seen, but no void.

### 3.4 Vault, pockets, cracks, rib and brows

**Base vault:** `y_c = 110 + 58·(1 − ρ²)^0.8`, with `ρ² = (x/190)² + ((z+30)/165)²` clamped at ρ ≤ 1; apex about (0, 168, -30).

**Pockets** are dark domes pushed up into the rock; their rims host stalactite clusters. Each is listed as centre (x, z), radius/depth → apex Y:

- **With a crack (light source):** P1 (-30, 25) 18/12 → 174, K1 · P2 (35, 40) 16/12 → 170, K2 · P3 (115, -35) 14/14 → 164, K3, the turntable "museum light" · P5 (0, -78) 18/10 → 174, K5, the causeway stairs · P6 (-90, -110) 20/15 → 160, K6, abyss · P7 (90, 10) 14/10 → 164, K7, abyss.
- **Without:** P8 (-150, 60) 24/20 → 138 · P9 (-60, 100) 20/16 → 147 · P10 (40, 112) 18/14 → 141 · P11 (-130, -130) 16/14 → 138 · P12 (-40, -150) 18/14 → 153 · P13 (40, -150) 16/12 → 151 · P14 (125, -140) 18/14 → 135 · P15 (165, 40) 16/12 → 129 · P16 (-100, 120) 18/14 → 124 · P17 (-165, 0) 14/12 → 139 · P18 (-70, -60) 16/12 → 172.

**Cracks K1-K7**, the light-shaft sources for chapter 07: lens-shaped slots 3-6 wide and 15-30 long along fractures, each under a capped **chimney** 12-20 deep (normals into the chimney air) with the SpotLight 4-6 studs above the mouth. **K4 is different:** its chimney runs straight through the West Brow, mouth at about (-124, 102, -48) above the penny.

**Causeway Rib:** a hanging keel, 34 wide at the root, flanks at 55-65°. Keel (-128, 120, -18) → (-84, 124, -27) → (-38, 127, -36) → (-6, 128, -43) → (28, 124, -52), then it fuses into the column's root flare at (54, ~115, -70). Rib, West Brow and column together are ref1's "fist"; the rib's five giants put their tips into the **top 10% of the Spawn frame**.

**West Brow** (ref1, top-left): lip (-112, 100, -15) → (-118, 96, -70) → (-128, 104, -105) → (-140, 118, -128), then it climbs into the north-west wall above FG2 (at least Y 142). The underside rises towards the wall at 23-28°. Two hard rules, both ray-tested: over each grotto the underside is at least crest + 14, and it clears every Spawn→crest and V3→crest ray by at least 6 studs. So W1 and W3 pour out from under the brow (from Spawn, W1's crest sits about 2° below its edge), while the ray to W2 passes east of the lip and W2 is never hidden.

**East Brow** (ref3, top): lip (138, 100, -78) → (140, 98, -40) → (146, 104, 0); the underside rises to Y 112 at the wall and stays at least Y 92 over the tunnel crown box (x 178..200, z -81..11), clear of the ring top at Y 86.

### 3.5 Interfaces: volumes that must stay rock-free

| Neighbour (chapter) | Rock-free volume | Contract |
|---|---|---|
| Training Deck (02/08) | x -72..72, z -17..87, all Y | Tips ≥ Y 125 above it |
| Causeway (02) | x -24..24, z -112..-13, Y ≤ 60 | |
| Terrace (03) | x -47..47, z -152..-108, Y 19.5..100 | Bluff ≤ Y 19.5 |
| Alcove interior (03) | inside jambs and back face, Y 19.5..70 | Computer wall, pylons |
| Gantry (02) | x 90..140, z -135..-85, Y ≤ 85 | Tips ≥ Y 90 nearby |
| Turntable (04) | cylinder r 30 around (115, -35), Y ≤ 60 | |
| Driveway (04) | x 138..192, z -50..-20, Y ≤ 70 | Tips ≥ Y 62 above |
| Tunnel ring (04) | bore r < 45, x ≥ 186 | Collar r 45-60 |
| Suit Vault (05) | x 78..152, z 53..122, Y 2.5..34 | Bench ≤ Y 2.0 |
| Penny Ledge (05) | above Y 15.25 in the shelf box | 16×16 pad at exactly Y 15.00, centred (-126, -48), movable on 05's request |
| West Wing Bridge (02) | x -98..-68, z -43..-7, Y ≤ 40 | Lands on rock at Y 15 |
| Falls curtains (06) | crest to Y -85, slot-wide, 3 in front of the wall, + 3 margin | |
| Light beams (07) | vertical cylinder r 6, K mouth to landing | Re-check if 07 tilts a beam > 10° |
| Exit portal (08) | within 20 of (0, 3, 82), below Y 40 | |

`shell_check.py` tests every one of these volumes (section 13).

## 4. Rock masses

### 4.1 Central Column (ref3, centre)

The column stands **between the causeway and the turntable**. Its axis is **(54, y, -70)**, drifting on a helix: `x = 54 + 3 sin(y/40)`, `z = -70 + 3 cos(y/40)`. It is built as the separate solid `B322_Shell_Column_RockWet`, wet all over: the rib seeps down it, which explains ref3's glints and feeds the drips.

Radius by height: Y -95 → 26 (roots into the basin) · -60 → 20 · -20 → 16 · 3 → 15 · 30 → 12 · **55 → 11, the waist** · 80 → 14 · 100 → 20 · 120 → 30 · above 140, 4-6 root lobes embed into the rib and vault.

Surface: 6 ropy flutes, 1.5-3 deep, twisting 70° over the height; subtle strata rings from the shared band table (0.5-1.2 proud, so the flow dominates); a root ledge at Y -60..-40 carrying 4 stalagmites.

**Hook for 07:** one cold rim on the west flank (K5 spill, or a shadowless PointLight, range ≤ 40) so the V1 mood render shows a luminance step of at least 1.3:1 at the column edge.

### 4.2 East Buttress

From the deck's east edge (V2) the column is behind the camera, so ref3's centre-right mass is the **East Buttress**: a twisted prow engaged in the east wall at **(180, y, 30)**, waist radius 12 at Y 40-70, flaring to 22 at the ceiling and into the abyss, merging with the annex mass and at least 7 studs from the ring's outer edge (z 11). It is part of `WallE` and costs no extra MeshPart.

### 4.3 Foreground rocks (ref1/ref4 bottom corners)

Spawn is at the centre of a 140-wide deck, so rocks beside the deck fall outside the 51° horizontal half-FOV. The nearest place that frames V1 is **just past the deck's north corners, flanking the causeway**:

- **FL-a** (-54, -27), r 8, top Y 24: 31° left, 8° up from Spawn.
- **FL-b** (-42, -46), r 10, top Y 12: 19° left.
- **FR** (60, -28), r 8, top Y 14: 31° right, hiding only the gantry's base.

Each is jagged and multi-planar with 2-3 peaks, and each carries a modelled **6×6 summit facet** for its perch box. FR may move within x 50..68, z -40..-22 if a deck-to-turntable connector needs the space.

### 4.4 Ledges and outcrops

**Penny Rock**, an island outcrop from the basin: top footprint x -150..-95, z -70..-20, with the **walkable shelf at Y 15.0** over x -146..-95, z -66..-24 (bumps +0..0.25, plus the pad). Crags rise to Y 22-30 on the west and north-west rims, framing the penny against the falls; the east and south sides drop as strata cliffs.

**Terrace Bluff**, ref1's rock below the computer: from the basin up to Y 19.5 at most, footprint x -50..50, z -158..-106, notched back to z -112 at x -24..24 so the causeway's last span lands clear. Its front cliff carries 3-4 strata ledges, 1.5-4 deep.

**Wall ledges:** hard strata bands protruding 2-4 studs, every 15-30 studs of height. They catch the shafts and hold stalagmites, and only occur where no walkable surface lies within 14 studs horizontally.

### 4.5 Spires

Each spire has an irregular 6-7-sided base at Y -95, tapers to 35% at 70% height, ends in a crown of 2-3 teeth, leans no more than 6° and costs about 1.5k tris. Spires use the **same band table** as the walls, so a stratum on the west wall reappears at the same height on SP3: that is what makes the cave one eroded mass, not a set of props.

Centre (x, z), base r, top Y: **SP1** (-110, -90), 12, 30, a V1 depth layer that hides at most the lower 40% of W2 · **SP2** (-100, 40), 10, 20, seen turning west on the deck · **SP3** (-172, 12), 12, 45, the V3 left-edge frame · **SP4** (-45, 118), 10, 18 and **SP5** (50, 125), 9, 6, for the southward view.

## 5. Stalactites

### 5.1 Size classes

| Class | Length | Base r | Radial segments, base→tip | Rings | Drip rings | Tris |
|---|---|---|---|---|---|---|
| **G** (giant) | 30-45 | 5-8 | 20→12 | 26 | 4-7 | ≈900 |
| **L** (large) | 12-30 | 2.2-5 | 14→8 | 14 | 2-4 | ≈380 |
| **M** (medium) | 5-12 | 0.8-2.2 | 10→6 | 6 | 0-2 | ≈110 |
| **S** (small) | 1.5-5 | 0.25-0.8 | 8 | 1 + tip | none (normal map only) | ≈18 |

Never fewer than 8 sides: the closest camera gets within 25-35 studs (in the annex), where a hexagonal spike shows facets ([Smooth shading cannot repair a faceted silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md)).

### 5.2 Shape: the `spike()` generator

t runs from 0 at the root to 1 at the tip.

**Profile:** `r(t) = r0·(1−t)^p · (1 + Σ a_k·exp(−((t−t_k)/σ)²)) · (1 + flute)`, with p = 0.85 for G (fat shoulder, long slender run), 0.95 for L and M, 1.1 for S.

**Drip rings:** amplitude a_k 0.06-0.12, width σ 0.02-0.04, spacing jittered 0.09-0.16, only for t in 0.15..0.85, so they read as ref3's stacked bands. **Surface:** 3-6 flutes at 4-8% of r twisting up to 30°, plus noise at 6-10% of the local r, frequency 1/(2r).

**Curvature:** `C(t) = R − t·L·ŷ + b·L·t²·d̂`, b 0.03-0.08. d̂ is one **global north-west drift**, (−0.71, 0, −0.71) ±25° per spike: the draught pulling towards the falls, the same way the strata dip. One rule makes the ceiling coherent.

**Tip:** the last 4% is a rounded drop of radius `max(0.12, 0.03·r0)`, never a needle; the single lowest vertex is the tip. **Root:** the spike starts 1.5 studs **inside** the ceiling (interpenetration is the join, no boolean), capped, and its last 12% flares into a root cone (1.6 × r0 for dominants) so it grows out of the rock instead of plugging into it ([Modular joins without shading or texture discontinuities](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)).

### 5.3 Cluster rules

**Make-up:** exactly **one dominant** per cluster. A G cluster carries 1-2 L, 3-5 M and 2-4 S; an L cluster carries 2-4 M and 3-6 S.

**Satellites:** length U(0.2, 0.6) × the dominant's, placed 1.0-2.6 × its base radius from its axis, roots fused into its root cone.

**No "comb"** (rows of equal spikes): neighbouring lengths in a cluster differ by at least 15%, no two tips share a height, and two satellites closer than 40° around the axis differ in length by more than 40%.

**Placement:** Poisson-disc on the ceiling surface, minimum spacing 22 studs between G clusters, 9 between L clusters, 3 between singles. Weights: brow and rib lips ×4, pocket rims ×3, fracture lines and strata lips ×2. At most 15% of spikes sit on featureless vault. **Soda straws:** most single S spikes line up along ceiling fractures, 1.2-3 studs apart, as real ones do.

### 5.4 Counts and distribution

**Total: 14 G, 50 L, 160 M and 360 S, which is 584 stalactites.**

| Zone | Area (x, z) | Ceiling Y | Lowest tip Y | G | L | M | S |
|---|---|---|---|---|---|---|---|
| Z1 Deck vault | -75..75, -15..90 | 150-174 | **125** | 0 | 8 | 30 | 70 |
| Z2 Causeway Rib | -150..54, -60..-15 | keel 120-128 | 82 | 5 | 9 | 26 | 50 |
| Z3 North / alcove | -110..95, -180..-110 | 130-155 (crown 70-96) | 78 (crown 80) | 3 | 9 | 28 | 60 |
| Z4 West Brow / falls | -200..-110, -180..-10 | 96-142 | 60 | 3 | 8 | 22 | 50 |
| Z5 East Brow | 135..195, -80..10 | 98-112 | 62 over the driveway, 55 elsewhere | 2 | 7 | 16 | 30 |
| Z6 North-east | 95..200, -190..-80 | 110-135 | 90 in the gantry box, 70 elsewhere | 1 | 5 | 14 | 30 |
| Z7 Annex | 72..160, 45..130 | 48-56 | 38 | 0 | 0 | 10 | 40 |
| Z8 Remainder | rest | 110-147 | 60 | 0 | 4 | 14 | 30 |

**The 14 giants**, as root (x, z) → tip Y:

- **Z2:** G1 (-128, -18) → 84 · G2 (-84, -27) → 84 · G3 (-38, -36) → 83 · G4 (-6, -43) → 86 · G5 (28, -52) → 88. From Spawn their tips sit 26-35° above the horizon.
- **Z3:** G6 (-75, -140) → 98 · G7 (68, -140) → 102 · G8 (95, -165) → 95. On the shoulders only, never over the alcove.
- **Z4:** G9 (-116, -95) → 68 · G10 (-112, -20) → 68 · G11 (-120, -135) → 66.
- **Z5:** G12 (150, -60) → 62 · G13 (156, -8) → 60, in V2's top band in front of the ring's arc.
- **Z6:** G14 (178, -160) → 80.

A spike that breaks its zone's lowest tip is shortened, never moved, then clipped against the 3.5 keep-outs.

### 5.5 Tips and drip VFX

`Shell/out/B322_Shell_DripTips.json` holds one record per spike, `{id, zone, class, tip:[x,y,z], over, landing_y, drip_ok}`:

- `tip` is the mesh's **actual lowest vertex** after noise, never the formula value.
- `over` (deck, causeway, penny, vault, gantry or abyss) and `landing_y` (first walkable surface, or -85 over water) come from a vertical ray through the blockout.
- `drip_ok` is true for about 20 tips: 6 over the deck, 3 over the causeway, 2 over the penny, 3 in the annex, the rest over the abyss near lights. Each needs a clear vertical ray to its landing. Chapter 06 attaches each drip at `tip − (0, 0.2, 0)`.

### 5.6 Stalagmites

There are **70**, all `RockSpike`.

**Shape:** profile `r(t) = r_b·(1 − 0.85·t^1.4)`, "pancake" rims every 0.5-1.2 studs (5-10% of the radius), a flattened dome top (with a 0.1-stud drip cup when paired), height 1.2-2.5 × base diameter: stubbier than stalactites.

**Placement** (count, height): penny crags outside the walkable box 12 (2-9) · Terrace Bluff ledges 10 (2-7) · FL/FR flanks, never a perch, 6 (1.5-4) · spires 12 (3-14) · waterline mounds at Y -85..-70 20 (4-12) · annex wall base inside the blocker strip 6 (1.5-3) · column root ledge 4 (3-8).

**Rules:** at least 8 sit directly under a stalactite tip (|Δxz| ≤ 1, clear line between them); none stands inside a walkable box.

## 6. Rock material language

### 6.1 Strata

All strata share one **bedding normal**: `n_bed = normalize(−0.111, 0.988, −0.111)`, a 9° dip towards the north-west. Water follows the beds, which is why it pours from the north-west wall.

**Band table:** 38 bands from Y -100 to 180, seed 322, thicknesses drawn from {3, 4, 5, 6, 7, 9} studs. Hard bands (25%) protrude +1.2..+2.5 with a chamfered lip and a crisp shadow line beneath; medium (45%) sit flush; soft (30%) recess −0.8..−2.0. Walls, column, spires, ledges and textures all read this one table, so strata stay continuous across objects.

### 6.2 Fractures and facets

**Two vertical joint sets** strike N20°E and N110°E, spaced 14-30 studs, cutting grooves 0.8-2.5 deep and 1-2.5 wide. **Facets:** each joint block (a warped 2D Voronoi cell) gets its own plane offset, tilted up to 8° and shifted ±1.5; these planes are the Telltale ink language. **Chips:** ridged multifractal, amplitude 0.3-0.6, scale 3-6. **If a review says "melted" or "blobby", raise the facet offsets first.**

### 6.3 Wetness

One material per MeshPart, so wetness is per chunk. **RockWet:** falls slots and chutes, the waterline band (Y -88..-68, noisy edge ±3) and the column. **RockCave:** everything else, with vertical seep streaks in its roughness map. Borders follow noisy lines, never straight cuts.

### 6.4 Textures

`Shell/shell_tex.py` (system Python, numpy + PIL) reuses `noise()` (FFT-seamless), `normal_from_height()` and `save()` from `Blender/Training315/scripts/tex_gen.py`. Output `Shell/tex/pbr_<Key>_{col,nrm,rgh}.png` at 1024², normals OpenGL +Y. **No metalness map**: rock has none, and skipping it saves memory ([Texture memory and reuse decisions](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Texture%20memory%20and%20reuse%20decisions.md)).

| Key | Tile | Albedo | Height (normal strength) | Roughness |
|---|---|---|---|---|
| `RockCave` | 20 studs | mean `#353B46`, clamped to `#20242B`..`#4A5260`; soft bands 3% warmer; saturation ≤ 0.15 | bedding lines every 1.5-3.5 studs 0.45 + Voronoi F2−F1 cracks 0.35 + ridged 0.25 + grain 0.1 (5) | 0.82; seep streaks 0.32; cracks 0.9; min 0.22 |
| `RockWet` | 20 studs | mean `#262B33` | bedding 0.2 + cracks 0.15 + vertical flow ripples 0.4 (3) | 0.28 ±0.08; streaks 0.18-0.22; min 0.18 |
| `RockSpike` | 6 studs | mean `#4C525C`; bands every 0.4-1.0 stud (±12%) | flowstone ripples and ring crests (4) | 0.45 ±0.1; crests 0.35 |

Base colour is material only: the ×0.6 crack darkening is grime, not ambient occlusion ([Keeping lighting out of the base-color map](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md)). Roughness varies at the scale of the material so walls never sparkle as the camera moves ([Roughness variation at the scale of the material](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)), and the minimums stop wet highlights under the shafts clipping to white. **The albedo deliberately sits above the master's `#16191F`**, which is the colour *in shadow*: an albedo that dark goes pure black in Roblox and gives the haze nothing to separate. The maps are pure noise, with nothing for moderation to flag.

## 7. Headless Blender method

Command: `"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python Shell/<script>.py -- stage=<s> seed=322`, working only inside `Blender/Batcave322/Shell/`.

**Files:** four scripts plus `shell_layout.json`, nothing more. `shell_build.py` (stages `blockout`, `skin`, `solids`, `spikes`, `export`), `shell_tex.py` (6.4), `shell_check.py` (every test in 13), `shell_render.py` (section 10).

**Reuse, do not rewrite:** `uv_world()`, `finalize()` and `export_fbx()` from `Training315/scripts/t315.py` (`export_fbx()` already writes `mesh_smooth_type='FACE'` with embedded textures), and `setup()`/`shoot()` from its `render.py`. Do **not** use `props_lib.export()`: it writes `mesh_smooth_type='OFF'`, which breaks the owner's smooth-model rule.

**Randomness:** always `random.Random(322 + 1000·zone + i)`, so builds are deterministic.

### 7.1 Stage `blockout` (master phase B gate)

Build the air volume (7.2 steps 1-2) remeshed at 4 studs, render V1-V4 in clay, and get the lead's approval against the references **before any detail work**: fixing a brow later means a full rebuild.

### 7.2 Stage `skin`: model the AIR, then flip it

1. **Heightfield block.** Build a 4-stud grid with its top at `y_c` (pockets added as radial bumps) and its bottom at -100. Boolean-**INTERSECT** it (Exact solver) with the **wall prism**: the wall line extruded from Y -100 to 200, with a vertex ring every 10 studs offset by o(y).
2. **Features.** **UNION** the grottos, the alcove (extruded plan plus arch), the socket (48-sided cylinder, x 182..200), the annex and the chimneys; **DIFFERENCE** the rib, the brows and the annex lid (lofted from their 3.4 polylines). Keep each input under 50k faces. Never run a boolean after displacement (slow, leaves slivers). No metaballs: their blends fight crisp planes and their memory explodes at this scale.
3. **Voxel remesh at 1.25 studs.** This gives one manifold of about 330k quads. Then form the wall-ceiling cove: a Laplacian Smooth (repeat 20, λ 0.5) limited to a vertex group within 20 studs of the junction.
4. **Delete the socket bore.** Remove faces with x > 186 that lie within 45 of the tunnel axis. Leave the hole open.
5. **Flip.** The air volume's outward normals point into the rock, so run `bmesh.ops.reverse_faces` on everything. **From here on, every skin normal points into the air, towards the player.** This is the master's "INWARD", and it is the build's most likely mistake.
6. **Displacement** along the air-side normal with `mathutils.noise` (positive protrudes into the cave), in this order: lobes (`fractal`, ±6, scale 40); strata (sawtooth on `p·n_bed` from the band table, 6.1); joints and facets (warped `voronoi`, 6.2); chips (`ridged_multi_fractal`, 6.2). The annex swaps strata for vertical drapery. Afterwards, run `BVHTree.overlap` of the skin against itself. It must find **0 self-intersections**; if it finds any, cut the lobe amplitude locally.
7. **Clamp to the interfaces.** Push any vertex that sits inside a keep-out back along −n to the keep-out surface + 0.5, then smooth that patch twice. A quarried, flat face is allowed at the alcove jambs (Bat-engineered).
8. **Decimate the whole skin once, before splitting** (collapse to about 136k). Decimating per chunk moves border vertices independently and **opens cracks**. Protect detail with a vertex group `w = max(w_near, w_sil, w_curv, w_iface)`: **w_near** 1 within 40 studs of any walkable surface or preview eye, fading to 0 at 120; **w_sil** 1 where `|n·v̂| < 0.3` for any sight-line eye; **w_curv** normalised mean curvature; **w_iface** 1 at contacts. **Verify the weighting direction first** on two identical displaced planes (weights 1 and 0, factor 20): the protected plane must keep more vertices. Record the result in RECEIPTS ([Distance simplification that protects the silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Distance%20simplification%20that%20protects%20the%20silhouette.md)).
9. **Normals on the whole skin.** Shade smooth with edges sharp above 50°, so fracture facets stay crisp ([Bevel width and weighted normals as separate choices](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)), stored as custom split normals **before** splitting so chunk borders share them. The collapse already produced triangles, so the shaded topology is the exported one ([Triangulation as a controlled export decision](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Triangulation%20as%20a%20controlled%20export%20decision.md)).
10. **Chunk.** Assign faces in order: wet regions, ceiling (above junction height − 5), abyss band (Y < -10), then wall sectors by the layout file's plan polygons. Merge islands under 50 faces into their majority neighbour, and copy each subset with its loop normals. Border vertices are exact duplicates, so there are no gaps and no shading steps.

### 7.3 UVs (tiled, no atlas)

- **Walls, wall-line unroll:** `u = s/20` (arc length from S0, clockwise), `v = (p·n_bed)/20`, so texture strata align with geometric strata. Where stretch exceeds 2×, fall back to `uv_world()` box projection with **patch smoothing** (3-pass majority vote over face neighbours, no single-face islands).
- **Ceiling:** `u = x/24`, `v = z/24`. **Solids:** box projection with patch smoothing.
- **Spikes and column:** cylindrical around their own axis, seam facing the nearest wall, away from every sight line ([UV seams chosen for material flow and visibility](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/UV%20seams%20chosen%20for%20material%20flow%20and%20visibility.md)).

Tiled textures without an atlas have no padding bleed ([UV padding that survives distant views](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/UV%20padding%20that%20survives%20distant%20views.md)); the real risk is **projection seams**, so check a checker-plus-arrows render of V1 and V5. Texel density is 51 px/stud on walls and 43 on the ceiling: geometry carries the macro detail, textures the meso ([Texel allocation by visible information value](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Texel%20allocation%20by%20visible%20information%20value.md)).

### 7.4 Stage `solids`

Column and spires are lathed along a curved axis; Penny Rock, Bluff and FL/FR are extruded footprints with flared, irregular sides, subdivided to about 1 stud. All get the same displacement stack in world space and **outward normals** (still "into the air"). At every contact they embed at least 1.5 studs with a root flare, never coplanar. Each solid is decimated whole, with the skin's weights.

### 7.5 Stage `spikes`

Ray-cast up against a `BVHTree` of the ceiling chunks to find each root, generate the spike (5.2), clip it against the keep-outs and the zone's lowest tip, merge per zone into `Spikes_Z#`, and write the tips JSON.

### 7.6 Stage `export`

One FBX, `Shell/out/B322_Shell.fbx`, via `export_fbx()` with `axis_forward='-Z'`, `axis_up='Y'`, `path_mode='COPY'`, `embed_textures=True`, every object at its local-map world position. Names are `B322_Shell_<Thing>_<Material>`, with `_01`/`_02` only when a chunk splits; names are a contract. Side files in `Shell/out/`: `B322_Shell_manifest.json` (tris, bounding box, material, RenderFidelity, CollisionFidelity per object), `B322_Shell_collision.json`, `B322_Shell_DripTips.json`, `shell_envelope.json` (wall line, vault parameters and features for chapter 08's boundary), `zfight_report.json` and `truth.json`.

**Pitfall:** `Metro186/tools/fbx_truth.py` hard-codes a `Metro186\import\*.fbx` glob. Copy it to `Shell/truth_shell.py` and point it at `Shell/out/*.fbx`.

### 7.7 MeshParts (35)

All names start with `B322_Shell_` and end with the material suffix:

- **RockCave:** `WallN_West`, `WallN_Alcove`, `WallN_East`, `WallNW`, `WallW`, `WallS`, `WallSE_Annex`, `WallE`, `WallNE`, `Abyss_North`, `Abyss_South`, `Basin`, `Ceil_Deck`, `Ceil_Rib`, `Ceil_North`, `Ceil_West`, `Ceil_East`, `Ceil_South`, `PennyRock`, `TerraceBluff`, `Fore`, `Spires`.
- **RockWet:** `FallSlots_West`, `FallSlot_East`, `Waterline`, `Column`.
- **RockSpike:** `Stalagmites`, `Spikes_Z1` … `Spikes_Z8`.

Every object stays under 20k tris. After import, confirm the manifest shows **3 texture sets, not 35 copies**.

## 8. Collision

Visual meshes are CanCollide, CanTouch and CanQuery false, CollisionFidelity Box, set by the integrator in Edit mode at import (plugin-only properties, never written at runtime). The JSON holds walkable rock plus **blockers** wherever rock meets a walkable edge; without them a walker passes through visible rock into the void ([Collision proxies that respect visible openings](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md), [Physics collision fidelity as a contract](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Physics%20collision%20fidelity%20as%20a%20contract.md)). All boxes have ry 0 and pitch 0.

| Name | Centre | Size | Note |
|---|---|---|---|
| `Shell_PennyShelf` | (-120.5, 14.0, -45) | (51, 2, 42) | Top at 15.0; includes the bridge landing |
| `Shell_PennyCrag_W` | (-148, 22.5, -45) | (4, 15, 46) | Blocker |
| `Shell_PennyCrag_N` | (-122, 22.5, -68) | (52, 15, 4) | Blocker |
| `Shell_AnnexBench_E` | (152, 1.0, 88) | (4, 2, 72) | Top at 2.0 |
| `Shell_AnnexBench_S` | (115, 1.0, 122) | (74, 2, 4) | Top at 2.0 |
| `Shell_AnnexWall_E` | (157, 25, 88) | (6, 46, 80) | Blocker; starts 2 studs in front of the face |
| `Shell_AnnexWall_S` | (115, 25, 127) | (90, 46, 6) | Blocker |
| `Shell_AlcoveJamb_W` | (-52, 45, -136) | (4, 50, 44) | Blocker |
| `Shell_AlcoveJamb_E` | (52, 45, -136) | (4, 50, 44) | Blocker |
| `Shell_FLa_Perch`, `Shell_FLb_Perch`, `Shell_FR_Perch` | on each summit facet | (6, 2, 6) | Top = facet − 0.3 |

**No collision** on ceilings, spikes, stalagmites, spires or abyss walls; a flyer landing on a spire falls through and GroundGuard311 returns them to Spawn. Flyer containment and grapple-queryable walls are chapter 08's call, built from `shell_envelope.json`.

## 9. Distance simplification

- **Build time:** the decimation weights (7.2 step 8) keep play-adjacent rock dense and protect silhouettes, lips and contacts at every range; abyss chunks and the basin, seen at grazing angles in the dark, are coarsest.
- **Roblox:** **RenderFidelity Precise on every shell chunk** (Edit mode). Automatic detail levels on a 150-stud chunk can drop while its near edge is beside the player; the 260k budget assumes full detail.
- **Quality tiers:** the opaque, static shell has nothing to strip, but at low texture quality **geometry must still carry the strata**. In an untextured V1, hard-band lips must read at 200 studs ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)).
- **Studio dolly test** (lead): camera from 350 to 50 studs towards the column, the north wall and the East Brow, with no pop or contour change.

## 10. Previews

`shell_render.py` calls `shoot(eye, look, 70, 1920, 1080)`: a 70° vertical FOV, Roblox's default.

| View | Eye | Look-at | Must show |
|---|---|---|---|
| **V1** Spawn (ref4, ref1 centre) | (0, 8.5, 70) | (0, 20, -150) | Alcove centred · shoulders · falls under the West Brow on the left · rib giant tips in the top 10% · FL/FR at the lower corners · the north ceiling filling the top band |
| **V2** East edge (ref3) | (65, 8.5, 0) | (180, 30, -12) | Socket about 10° left · Buttress about 21° right · G12/G13 and L spikes over the ring's arc |
| **V3** West edge (ref1, left third) | (-65, 8.5, 20) | (-140, 40, -80) | Penny Rock centred · crags · the W1-W3 slots · brow at the top · SP3 at the left edge |
| **V4** Vault (ref2) | (90, 8.5, 60) | (140, 12, 110) | Annex corner centred · flowstone walls · the lid |
| V5 Ceiling | (0, 8.5, 35) | (0, 160, 10) | Pockets, cracks, Z1 clusters |
| V6 Abyss | (-70, 8.5, 30) | (-130, -85, 10) | The undercut receding into haze |
| V7 Column | (18, 18, -95) | (54, 50, -70) | Waist, flutes, root flare, no facets |

Three passes:

1. **Backface:** flat grey, a **magenta world**, `use_backface_culling = True`, and a preview-only stand-in tube in the socket (r 34..46, x 190..250, capped). Count magenta pixels with numpy (R > 200, G < 60, B > 200), also from 6 random probe cameras inside the air volume.
2. **Clay:** neutral grey, one soft top light, for form and facets.
3. **Mood:** world `#0E1018`, haze `#2A2F4A`, cold `#C9D8FF` spots in K1-K7, an emissive screen stand-in (x -20..20, Y 24..44, z -149, `#BFE6FF`) and two warm points at the pylons.

Stand-ins live in a `PREVIEW_ONLY` collection; export uses an explicit object list. Build side-by-side sheets (reference left, mood right): `cmp_V1_ref4.png`, `cmp_V2_ref3.png`, `cmp_V3_ref1.png`, `cmp_V4_ref2.png`. **Look at every image yourself**: a passing script is not a visual sign-off ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).

## 11. Pitfalls

| Pitfall | How to detect it | Fix |
|---|---|---|
| **Skin normals pointing into the rock** | **Air-side test:** p + 0.5n inside the air volume (BVH parity) for ≥ 99.5% of sampled faces; magenta pass | Reverse the faces; never go double-sided ([Separating reversed faces from broken custom normals](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Separating%20reversed%20faces%20from%20broken%20custom%20normals.md)). |
| Cracks between chunks | Border positions off by more than 0.001, normals by more than 1° | Decimate before splitting |
| Faceted silhouettes | 200% crops of V1-V7; grazing clay renders | More segments, higher w_sil |
| Clay or blob look | Clay pass next to ref1 | Raise facet offsets and joint depth |
| Coplanar rock and steel | `zfight_check.py` on the merged set | Embed or float by at least 0.05 |
| Projection seams, visible tiling | Checker renders; V1 clay vs textured | Patch smoothing; geometry carries the variation |
| Black void in Roblox | Albedo mean below `#2E333C` | Lift the albedo, never add emission |
| Importer 100× scale and per-mesh 180° yaw | After import, the alcove must face north and the socket east | Apply truth.json and the per-mesh yaw ([Pivots and true dimensions through the importer](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Pivots%20and%20true%20dimensions%20through%20the%20importer.md)) |

## 12. Budget (shell ≤ 260k tris)

| Item | Tris | MeshParts |
|---|---|---|
| Wall skins | 70,000 | 9 |
| Abyss and basin | 14,000 | 3 |
| Ceiling, brows, rib, pockets, chimneys | 44,000 | 6 |
| Falls slots and waterline | 10,000 | 3 |
| Column | 15,000 | 1 |
| Penny Rock and Bluff | 18,000 | 2 |
| FL/FR | 9,000 | 1 |
| Spires | 7,500 | 1 |
| Stalagmites | 8,000 | 1 |
| Stalactites, roots included | ~60,000 | 8 |
| Reserve | 4,500 | – |
| **Total** | **260,000** | **35** |

## 13. Acceptance checklist

Put all evidence in `Shell/out/`.

1. **Files.** Everything in 7.6 exists; every name matches `^B322_Shell_[A-Za-z0-9]+(_[A-Za-z0-9]+)*_(RockCave|RockWet|RockSpike)(_\d{2})?$`.
2. **Budget.** ≤ 260,000 tris, ≤ 20,000 per object, ≤ 35 MeshParts, each budget row within ±15%.
3. **Normals.** Air-side test ≥ 99.5% per skin chunk; outward test (p + 0.5n outside the solid) ≥ 99.5% per solid; 0 skin self-intersections.
4. **Backfaces.** **0 magenta pixels** in V1-V7 and the 6 probe views.
5. **Z-fighting.** `zfight_check.py` (`-- out=<json> <fbx…>`) reports **0 ZFIGHT and 0 NEAR** on the shell alone and merged with every other group's current FBX ([Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md) tooling).
6. **Seams.** Border positions within 0.001, normals within 1°, no shading step in V5 clay.
7. **Keep-outs.** 0 rock vertices inside any 3.5 volume; every zone's lowest tip holds (nothing over the deck below Y 125).
8. **Ray tests.** V1: 0 hits on 25 rays to the screen wall and both pylon tops; W1 and W2 crests visible with the brow clearing their rays by at least 6; rock covers at least 60% of the 30-38° band (ID render). V2: socket and turntable centres visible. V3: penny pad and W1/W3 crests visible.
9. **Column separation.** In the V1 mood render, the column's luminance step is at least 1.3:1.
10. **Stalactites.** Class counts within ±10% of 5.4; one dominant per cluster; the 15% rule holds; the 14 giants within ±3 studs of their positions; one tips-JSON entry per spike, each tip within 0.05 of the mesh's lowest vertex; every `drip_ok` path clear.
11. **Stalagmites.** 70 ±5, with at least 8 pairs, and none inside a walkable box.
12. **Silhouettes.** Two reviewers check 200% crops of the column, giants, brows, FL/FR and spires. **Any visible facet fails.**
13. **Composition.** Every row of the section 2 table is visible in its region on the four `cmp_*` sheets. Failures are written down, not explained away.
14. **Textures.** 3 sets at 1024², no text; normal orientation verified (bumps raised under a top light); albedo mean ≥ `#2E333C`; roughness minimums hold.
15. **Collision.** Every box inside the envelope; shelf top exactly 15.0, bench tops 2.0.
16. **Paperwork.** RECEIPTS lines for every section 2 row plus the Decimate direction test; an honest `Shell/out/SELF_GRADE.md` listing the gaps.
17. **Studio** (the lead only; Shell builders never touch Studio): import, apply truth.json and the per-mesh 180° yaw, set Precise, Box and CanCollide false, pass the dolly test (section 9), put V1-V4 screenshots beside the references (V1 must match ref4, master 13.2), and walk the penny shelf, annex edge and alcove jambs without ever passing into rock ([World acceptance routes before a detailed art sign-off](../../../14%20Studio%20Production/Knowledge/Development/World%20design/World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md)).

Until all 17 pass and the owner has seen the screenshots, the shell is a candidate.
