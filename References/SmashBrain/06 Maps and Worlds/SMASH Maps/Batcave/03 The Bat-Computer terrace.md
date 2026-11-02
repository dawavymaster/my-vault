---
title: "03 The Bat-Computer terrace"
tags: [maps, batcave, batcomputer, screens, figma, blender, lighting, brief]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# 03 The Bat-Computer terrace

Related: [Batcave 322 - master brief](00%20Batcave%20322%20-%20master%20brief.md) · [02 Platforms, stairs, trusses and railings](02%20Platforms,%20stairs,%20trusses%20and%20railings.md) · [07 Lighting, atmosphere, colour script and audio](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [08 Gameplay, tutorial, collision, performance and acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md)

Builders: the **Computer builder** (headless Blender, group `Comp`) and the **Figma builder** (screen art). The integrator places carriers, lights and scripts in Studio. The master wins over this chapter; the owner's newest words win over both.

Coordinates are **local** to `workspace.TrainingGrounds` (world X = local X + 6000). X = east, Y = up, **-Z = north**. Blender = (X, -Z, Y). Every contact in this zone is an **overlap of 0.1** or a float of at least 0.05 unless stated, so no two faces are ever coplanar (master rule 5).

## 1. Intent

This is owner must-have 5, "a huge computer setup", and the visual climax of the map. From Spawn it is the first and brightest thing you see: a curved wall of blue-white screens in a tall recess in the back rock, framed by two massive steel pylons crowned with white globe lamps, a dark header beam above, and the black silhouette of an empty high-backed chair against the glow. Up close it rewards a visit: a horseshoe console, keyboards, blinking server racks, cable looms climbing into the dark, a robotic crane arm over a holo-map table, and screens that are alive. The mood is cold, precise, quiet and slightly eerie. Nothing clips to white, nothing strobes, nothing is cartoonish.

## 2. References

Open all four with the Read tool before modelling and before every preview review ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).

| Ref | Region | What we take |
|---|---|---|
| ref1 | centre, x 470-800 / y 40-370 | A tall rock recess; twin compound pylons with X-braced webs; four white globes on an X-bracket per pylon; a heavy vented header beam over the screens; vertical "organ" slats above it with three small lit slits; a wide glowing screen composite; a low console with lit panels; a high-backed chair seen from behind; uplights at column bases |
| ref3 | right half, x 1280-1960 / y 330-900 | Crane arm: lattice mast with a ladder cage, a big disc shoulder, box arms, a disc elbow, a vertical white lamp head with cyan side lights over a **holo table** glowing cyan with amber accents; floods on thin poles |
| ref4 | centre, x 100-260 / y 0-140 | **The first in-game view:** the composite centred and brightest (aspect about 2.1:1), a halo of tiny cold LED points, a 2×2 globe cluster high on each pylon, cluster spacing about 2.7× the main screen width |
| ref2 | left wall screens | Thin dark bezels, blueprint content in blue-white, rock behind steel framing |

Write one receipt line per object group (Pylons, Lamps, Alcove, Screens, Console, Crane, Holo, Floods) into `Blender/Batcave322/out/RECEIPTS.md`, citing the regions above. Never copy watermarks, text or artwork from the references.

## 3. Vault notes applied

- [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md) and [Rules for Claude](../../../99%20Vault%20Administration/Rules/INDEX.md): layered Figma art and a stricter moderation lint (14.3).
- [UI style guide](../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md): Figma first, exact sizes, screenshot comparison, Oswald family. Screens are **diegetic monitors, not menus**, so no gold chrome, hexagons or ink outlines.
- [Metropolis ad screens](../Metropolis%20ad%20screens.md): the proven carrier, bezel and layer-module pattern, whole-pixel scrolling, and distance/facing gating.
- World design: [Landmark hierarchy](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md) (this is landmark rank 1; its cone is protected, 4.3); [Atmospheric depth](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Atmospheric%20depth%20without%20erasing%20navigation%20cues.md) (S0 luminance target, 14.2); [Dark-map character separation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md) (warm pylon key from above against the screen backlight); [Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md), [Clearance envelopes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md), [Camera space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md), [Vertical routes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md).
- Modelling: [Bevel width and weighted normals](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md), [Smooth shading cannot repair a faceted silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md), [Collision proxies](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md), [Lighting out of base colour](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md), [Texel allocation](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Texel%20allocation%20by%20visible%20information%20value.md), [UV padding](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/UV%20padding%20that%20survives%20distant%20views.md), [Pivots and true dimensions](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Pivots%20and%20true%20dimensions%20through%20the%20importer.md).
- Performance: [Render cost](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20cost%20versus%20visual%20complexity.md), [Texture memory](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Texture%20memory%20and%20reuse%20decisions.md), [Transparency overlap](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md), [Graceful quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md).
- Audio: [Loop lifecycle](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md), [Environmental transitions](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Environmental%20transitions%20without%20mix%20jumps.md).
- Pipeline: [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md), [Local file servers](../../../13%20Tools%20and%20Plugins/Production%20Guides/Local%20file%20servers.md), [Gotham City](../Gotham%20City.md) (dark-map lights without shadows), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (never blinding white, smooth not faceted, non-mesh VFX).

## 4. Layout

### 4.1 Plan (north up)

```
 z -170  ┌──────────── alcove back wall x ±24 · organ fins ────────────┐
 z -160  │        ╭─S1L─╮═══════════ S0 32×18 ══════════╭─S1R─╮        │  main tier Y 27-45
         │       ╱      ╲          upper tier S2       ╱      ╲       │  upper tier Y 46.3-53.2
 z -148 ─┼─[cab]──────────── mouth x ±33.5 · header Y 56-59 ──────[cab]┼─
 PYLON W │  dais wing Y 23        ╭ desk ╮ chair (0,23,-136)  dais wing │ PYLON E + crane mast
 z -137 ─┼── side steps ──────┬── front lobe x ±18 ──┬────── side steps ┼─
         │ RACKS x -44..-40.8 └── front steps x ±12 ─┘   HOLO (24.5,-122.5)
 z -108 ─┴── rail ─── newel -10.75 ═══ stair arrival (ch.02) ═══ newel 10.75 ─── rail ──┴─
        x -45                              x 0                                  x 45
```

### 4.2 Coordinate table

| Element | Extent or centre | Top Y |
|---|---|---|
| Terrace deck (walkable) | x -45..45, z -148..-108; slab Y 19.8-21.0 | 21.0 |
| Dais back wings | x -33.5..33.5, z -148..-137 | 23.0 |
| Dais front lobe | x -18..18, z -137..-125.4 | 23.0 |
| Front steps | x -12..12; riser faces at z -123.8 and -125.4 | 22/23 |
| Side steps (×2) | x ±21..±31; riser faces at z -135.4 and -137 | 22/23 |
| Alcove floor | mouth x ±33.5 (z -148) to back x ±24 (z -170) | 23.0 |
| Header beam | x -33.5..33.5, z -150..-148, Y 56-59 | 59 |
| Screen wall | arc about H (0, 27, -136); S0 face z -160 | 53.8 |
| Console desk | horseshoe about (0, -136), r 4.2-7.0, φ ±80° | 25.8 |
| Chair | pivot (0, 23, -136), yaw +8° | 29.6 |
| Pylons | x ±33.5..±51.5, z -148..-137 | 100 (into rock) |
| Lamp clusters | (±42.5, 62, -133.5) | 64.5 |
| Server racks | x -44..-40.8, z -136..-120 | 29 |
| Holo table | centre (24.5, 21, -122.5), top 10 × 6 | 24.4 |
| Crane | mast on E pylon Y 52-78; head to (24.5, 30, -122.5) | 78 |
| Pole floods | (±43, 21, -110.5) | 35 |
| Railings | x ±44.8 and z -108.2, gap x ±10.75 | 24.5 |

The pylons' outer 6.5 studs stand beyond the deck on their own legs (within the master's ±10 tolerance); the walkable deck stays exactly 90 × 40.

### 4.3 Interfaces

- **I-02a, stair arrival (chapter 02):** the final causeway stair run's top nosing lies on z -108.0 at Y 21.0, clear width 20 (x -10..10). My newels stand at (±10.75, 21, -108.2), 0.35 square; chapter 02's handrails end 0.1 short of them. If chapter 02 needs another width, tell the lead and the newels move to ±(W/2 + 0.75).
- **I-02b, protected sight line:** no opaque causeway element may rise above **y = 8.5 + 0.0804·(70 − z)**, the line from the Spawn eye (0, 8.5, 70) to S0's bottom edge (0, 27, -160). That is Y 15.3 at z -15, 19.0 at z -60 and 22.2 at z -100. Open railings may cross it.
- **I-02c, kit:** deck, fascia, railing and LED profiles come from `Blender/Batcave322/Structure/kit_steel.py`. Fallbacks are given in 5 and 13. Edge LEDs continue chapter 02's 4-stud pitch.
- **I-02d (optional):** a gantry link may arrive at x 45, z -124..-116, Y 21. That railing segment is a separate, deletable sub-mesh.
- **Chapter 01:** subtracts the alcove cutter (6.1); a rock face 0.2 behind the pylon backs (z ≈ -148); a rock shelf top at Y 22.6 ± 0.1 under the alcove floor; an overhang at Y 96-104 over x -60..60, z -150..-128 for the pylon tops; cable fissures at (0, 88, -162) and at each pylon top.
- **Chapter 04** shares the emblem (14.4); C2 shows the Batmobile. **Chapter 05** supplies the suit mesh for S1R. **Chapter 07** owns the final lights, Bloom and sounds (section 16 is a request). **Chapter 08** merges the collision and may add an anchor `ComputerView` at (0, 26.5, -110) facing -Z.

### 4.4 The Spawn read

Roblox's default lens (70° vertical, about 102° horizontal at 16:9) is wider than ref4's. A width W at distance D fills W / (2·D·1.2448) of the frame.

| Element | Width | Distance | Fraction of frame | ref4 |
|---|---|---|---|---|
| S0 | 32 | 230 | 5.6 % | 7.2 % |
| Composite | 54.5 | 225 | 9.7 % | 9-14 % |
| Cluster centres apart | 85 | 204 | 16.7 % | 19.4 % |

So the **proportions** match ref4: cluster spacing ÷ S0 = 2.66 (ref4 2.7), composite aspect 2.0 (2.1), pylon ÷ S0 = 0.56 (0.6-0.9). The absolute size is about 0.65× because of the lens; matching it would need a computer 1.6× larger than the site allows. The acceptance test therefore compares the **centre 62 % crop** of the Spawn shot with ref4, and the full frame for brightness rank.

From the Spawn eye the chair masks a 3-stud slot of S0 (Y 27-32): the intended silhouette.

**Clearances:** centre lane 24 wide from the arrival to the dais; racks to dais 22.8; holo to the east railing 15.3; desk to S0 17. Nothing overhead below Y 56 except the crane head above the table.

## 5. Deck, dais and steps

- **Slab:** 90 × 40 × 1.2, `SteelPlate`, with seams as a 6-stud normal-map grid. Seams fall at x = ±3, ±9 ..., so the centre line is a plate centre.
- **Fascia:** `SteelBeam` 0.5 × 1.6 (Y 19.48-21.08) round the south, east and west edges. Its top stands 0.08 proud as a nosing lip; collision is the deck box.
- **Edge LEDs:** 39 studs 0.3 × 0.12 × 0.3, every 4 on the fascia at Y 20.6.
- **Substructure:** N-S girders 1.0 × 1.6 at x ±8, ±24, ±42; cross beams every 10; column bents at z -112 and -130 under x ±12 and ±42 (2.4 box columns down to Y -40, where they fade into haze), X-braced. North of z -142 the slab rests on the rock shelf.
- **Wear:** scuff paths in the roughness map along the walking lines; grime in seams; no painted lines or chevrons.
- **Dais:** a T-shape (4.2) with its body from Y 20.9 to 23.0. `SteelPlate` top 0.4, `SteelBeam` faces with a vent band at Y 21.6. Unstepped edges carry a 0.08 cyan hairline instead of a railing (the drop is only 2).
- **Steps:** 1.0 risers, 1.6 treads, brushed anti-slip nosings; riser 2 of the front steps carries 12 cyan dots at Y 22.5. The side steps let players reach the wings below S1L/S1R.
- **Alcove floor:** plates Y 22.4-23.0, bedded 0.2 into the rock shelf, walkable only up to the screen faces.

## 6. The alcove

### 6.1 Cutter (for chapter 01)

Ship `Comp/out/B322_Comp_AlcoveCutter.blend`, a solid lofted between two profiles:
- **Mouth** at z -148: x ±33.5, jambs to Y 78, a slightly pointed irregular arch to a crown at Y 90, lip flared 2 outward so rock overhangs the pylons' inner faces by up to 1.
- **Back** at z -170: x ±24, sides to Y 74, crown at Y 86.

Chapter 01 roughens the cut; the back wall stays within ±0.6 of flat behind x -20..20.

### 6.2 Liner, header and organ

- **Side walls:** four box ribs 1.0 × 1.4 per side, every 6, floor to Y 62, bedded into the rock. `SteelPlate` vent panels between them up to Y 38; raw rock above (ref2).
- **Header beam** x -33.5..33.5, Y 56-59, overlapping both pylons: a vent band at Y 57.6 (0.08-deep slots, ref1) and bolted flange plates at the thirds. From Spawn it is the dark band between the glowing screens and the organ.
- **Spines:** two I-beams behind every housing, with struts back to the rock.
- **Organ:** eleven `SteelBrushed` fins 0.8 × 2.4 at x = -20..20 every 4, from a sill at Y 59 to 2 below the rock (about Y 84 in the centre, Y 76 at the ends). Three **light slits** 0.4 × 7 at x -4, 0, 4, Y 64-71, Neon `#8FC8E8`. From Spawn the header hides the back wall below Y 63.6, so the slits sit just above it, as in ref1.

### 6.3 LED halo (ref4's sparkles)

`B322_Comp_Halo_LEDCyan`, Neon `#9CC9E6`, made of bevelled 0.25 cubes:
- 21 along the header's lower edge (x -30..30 every 3, Y 56.3);
- 16 in vertical rows on the pylons' inner faces (Y 27..55 every 4);
- 8 under the upper-tier wing housings.

The object also holds the organ slits and S0's hairline. No lights.

## 7. The screen wall

### 7.1 Geometry

Every screen faces the operator's head point **H = (0, 27, -136)**. S0 is flat at radius 24. S1L/S1R are turned (φ = ±51.8°) so their housings meet S0's and their normals hit H. The upper tier tilts 12° forward, which also faces Spawn better.

Each screen consists of:
- a **carrier** Part (15.1);
- a **housing** in `B322_Comp_Screens_SteelBeam`: 0.6 bezel, 1.6 deep, 0.15 outer chamfer. Its lip sits 0.15 in front of the face and overlaps the carrier edge by 0.1;
- **spines** behind it.

| ID | Viewing size | Carrier centre | Orientation (X, Y, Z) |
|---|---|---|---|
| S0 | 32 × 18 | (0, 36, -160.1) | (0, 180, 0) |
| S1L | 16 × 18 | (-22.00, 36, -153.30) | (0, -128.2, 0) |
| S1R | 16 × 18 | (22.00, 36, -153.30) | (0, 128.2, 0) |
| S2C | 32 × 7 | (0, 49.74, -159.37) | (-12, 180, 0) |
| S2L | 16 × 7 | (-21.43, 49.74, -152.85) | (-12, -128.2, 0) |
| S2R | 16 × 7 | (21.43, 49.74, -152.85) | (-12, 128.2, 0) |
| C1 | 6.4 × 3.6 | (-4.60, 28.2, -139.86) | (-8, -130, 0) |
| C2 | 6.4 × 3.6 | (4.60, 28.2, -139.86) | (-8, 130, 0) |
| C3 (Top face) | 4.0 × 1.0 | (0, 25.80, -142.2), 0.12 thick | (0, 0, 0) |
| RK (Front faces +X) | 15.6 × 7.2 | (-40.68, 25.2, -128) | (0, -90, 0) |
| HT (Top face) | 9.6 × 5.6 | (24.5, 24.31, -122.5) | (0, 0, 0) |
| HS1 / HS2 (Top face) | 5.6 × 5.6 | (24.5, 25.3 / 26.3, -122.5) | (0, 0, 0) |

- Orientations are Roblox `Orientation` in degrees (YXZ); every LookVector points at H. Wall carriers are 0.2 thick, the others 0.1.
- The main tier spans Y 27-45 (housings 26.4-45.6). The upper tier starts at Y 46.3 (housing bottom 45.7, a 0.1 gap) and reaches 53.15.
- The composite projects to 54.5 × 27.4. The S1 outer housing edges sit at (±27.24, -146.48).
- Top-face GUIs: build a test label first and yaw the carrier 180° if it reads inverted.

**Mullions:** 1.0 caps at the S0/S1 joints, yawed ±25.9°, plus a transom cap at Y 45.15-46.15, both 0.12 in front of the housings and covering bezel only.

**Arc-end cabinets** (`B322_Comp_Cabinets_SteelBeam`, x ±27.6..±33.4, z -149..-145.5, Y 23-31) close the service void behind the screens.

### 7.2 Why S0 dominates

S0 is the biggest panel (576 studs² against 288), central, untilted and brightest (Brightness 1.30 against 1.00, mean luma at least 0.36, 14.2), and the only one with a cyan bezel hairline. The dark header frames it above, the chair silhouette in front, a floor light pool below (16.2).

## 8. Console, keyboards and chair

- **Desk:** a horseshoe ring sector round (0, -136), inner radius 4.2, outer 7.0, φ -80°..80° from -Z, 40 arc segments, top Y 25.8.
  - The front skirt is undercut 0.8 for knees, the top edge chamfered 0.12.
  - A raised back rail (0.35 × 0.5) carries twin-link arms for C1/C2 (housings 0.4 bezel, 0.5 deep, bottoms at Y 26.4) and a cyan hairline.
  - Two conduits drop into the dais; six status pips sit on the outer face.
- **Main keyboard** (`Console_RubberBlack`): (0, 25.86, -140.75), 3.4 × 0.18 × 0.9, tilted 4°, with 18 × 5 bevelled keycaps.
- **Other controls:** keypads 1.2 × 0.9 at φ ±40°; a trackball (0.5 sphere, 24 segments) and joystick at φ +62°.
- **The tray:** a silver tray with teapot and cup at φ -65° (`Console_SteelBrushed`, about 300 tris): the butler's quiet presence. Cut it first if over budget.
- **Chair:** decorative, with no Seat (a seat would trap players, bots and the tutorial).
  - Pivot (0, 23, -136), yaw +8°, as if someone just stood up.
  - Base plate Ø3.0 bedded 0.05; pedestal Ø0.8 (32 segments); seat shell 2.6 × 2.4 with its top at Y 25.0.
  - The backrest tapers from 2.4 to 2.0, reclines 12° and tops out at **Y 29.6**. The headrest corners rise into two low 0.3 flares: a hint of the cowl, never cartoon ears.
  - Curved `SteelBrushed` back shell, quilted `RubberBlack` upholstery (quilting in the normal map), padded armrests, three pips on the right arm.
  - Subdivision level 2, then a limited dissolve; check the silhouette flat-black before shading.

From Spawn the chair's back is the dark shield against S0.

## 9. Pylons and lamp clusters

Two mirrored compound towers (x ±33.5..±51.5, z -148..-137) rise from the deck, and on their outer part from their own legs (down to Y -40), to Y 100 inside chapter 01's overhang.

- **Inner column:** 5 × 5 at x ±33.5..±38.5, z -146..-141. A full-height recessed channel 1.2 wide carries the halo LEDs and, on the west pylon, the rack cable ladder.
- **Outer column:** 8 × 8 at x ±43.5..±51.5, z -147..-139, with 0.2 chamfered corners and panel joints every 4.
- **Web:** set back 1.5 between the columns, X-bracing (0.7 box) in 12-stud bays with gussets.
- **Girts:** 1.2 × 1.0 at Y 33, 45, 57, 69, 81 and 93 with bolted flanges. A 2-tall **lamp girt** at Y 61-63.
- **Plinth:** stepped, Y 20.9-23.5.
- **Materials:** faces `SteelBrushed` (`#4A5059`, reading pale where light hits, as in ref1); bracing and girts `SteelBeam`.

**Lamp clusters:**
- An arm 0.8 × 0.8 runs from the lamp girt at (±42.5, 62, -137) forward 3.5 to a hub (Ø1.2, 32 segments).
- Four X-arms at 45° (3.5 long) end in sockets.
- **Globes:** Ø2.0, 24 × 10 UV spheres, smooth shaded, at (±42.5 ± 2.5, 62 ± 2.5, -133.2). Object `B322_Comp_LampGlobes_LEDCyan`, Neon `#D8CCB4`: warm white that never clips.
- One PointLight in each hub.

From Spawn each pylon shows ref4's square of four soft dots, above and outside the composite.

**Uplights:** four flush fixtures at (±37, 21, -135.6) and (±41.5, 21, -135.6), lenses in `B322_Comp_WarmLens_LEDCyan` (`#CFC3AE`). Each drives a flat light-wash Beam up the pylon face (16.2) instead of a real light.

## 10. Racks, cables and trays

**Racks:** six cabinets 2.6 × 3.2 × 8 at x -44..-40.8, z -136..-120, facing +X.
- Each has chamfered frame posts, a door with a perforated lower panel (normal map, no alpha), an LED window recess 1.8 × 3.6, a handle, brush grommets on top and feet bedded 0.05.
- Cabinets 2 and 5 also have a 1.5 × 0.85 status-screen recess.
- All blinking comes from one SurfaceGui on the transparent `RK` carrier: no Neon, no lights.

**Cable looms** (`B322_Comp_Cables_RubberBlack`), climbing into the dark as the master asks:

| Loom | Route | Strands |
|---|---|---|
| West | rack tops → 1.2 cable ladder up the W pylon at x -42 → Y 100 fissure; two loops sag 0.8 out from the face at Y 38-46 and 70-78 | 8 |
| Alcove | screen spines → behind the header → clamped up the organ fins → fissure (0, 88, -162); catenaries between clamps 6 apart, dark lines against the lit organ | 3 × 5 |
| East | crane mast top → up the E pylon at x 36 → Y 100, including the crane hoses | 5 |

- Tubes have 8 sides up to Ø0.4 and 10 sides for Ø0.5-0.8, smooth shaded.
- Clamp bands every 6 studs; each bundle twists one turn per 20 studs so it never reads as pipes.
- Every cable end beds 0.1 into what it enters.

**Floor trays:** two 1.2-wide channels cut 0.5 into the deck, with cables inside and alpha-cut `SteelGrate` covers whose top is at **Y 20.94** (0.06 below the deck, never coplanar).
- West: from the racks at (-40.8, -130) east to the lobe face at x -18.
- East: from the holo table's north edge (24.5, -125.5) north to z -130, then west to x 18.

A scrolling Beam under each grate shows data pulses (16.2); the trays sit inside the deck collision.

## 11. Crane arm (ref3)

Mounted on the east pylon's front face:
- **Mast:** square lattice 2.6 × 2.6 (corner tubes Ø0.3, 16 sides, zig-zag lacing) at x 34.7..37.3, z -137..-134.4, Y 52-78. Three clamp arms hold it to the pylon; a caged ladder runs up its south face.
- **Shoulder:** at (36, 50, -133), a slewing drum Ø3.6 × 1.6 with a cap disc Ø4.4 and a bolt circle. Joint axes run along (0.674, 0, 0.739), perpendicular to the arm plane.
- **Upper arm:** box 1.4 × 1.0 to the elbow at (29.35, 46, -126.93), 24° down, with a hydraulic piston and a hose loop.
- **Elbow:** disc Ø3.2.
- **Forearm:** box 1.1 × 0.8 to the wrist at (24.5, 37, -122.5), 54° down.
- **Head** (`B322_Comp_CraneHead_SteelBrushed` + `B322_Comp_CraneLens_LEDCyan`, pivot (24.5, 37, -122.5) in the manifest):
  - a wrist block (Y 35.5-37);
  - a lamp housing 1.6 × 3.0 × 1.2 carrying a tall lens 0.8 × 2.4 (Neon `#D6E6F2`) and two tiny cyan side lights;
  - three claws splayed 20°, lowest point **Y 30**, 5.6 above the table.
- **Idle motion** (flag `CraneIdle322`, default on): the client yaws the head ±18° on a 14 s sine.

From Spawn the forearm and head cut across the S1R/S2R glow as a mechanical silhouette, as in ref3.

## 12. Holo table (ref3)

- **Body:** top 10 × 6 with 0.8 chamfers and a 0.3 rim (top Y 24.4), on two trapezoid vented plinths bedded 0.1. A cyan underglow strip runs round the base with its bottom at Y 21.3.
- **Glass:** `B322_Comp_Holo_ScreenGlass` at **Y 24.2**, Glass, Transparency 0.35, colour `#0B1E30`.
- **Hologram:** non-mesh, per the owner's VFX rule. Three stacked SurfaceGui slices (HT, HS1, HS2) form a layered city, plus a FaceCamera Beam column, a mote emitter and PointLight L4.
- Solid to Y 24.4; standing inside the hologram is fine.

## 13. Railings and pole floods

**Railings** (`B322_Comp_Rails_SteelBrushed`, chapter 02 module if available):
- Fallback profile: 3.5 tall (top Y 24.5); 0.35 posts every 4 with chamfered caps; a flat top rail 0.5 × 0.25; two Ø0.18 mid-rails (20 sides) at Y 22.5 and 23.6; a 0.3 kick plate.
- Runs: x ±44.8 from z -108.2 into the pylon faces (overlap 0.1); z -108.2 from x ±10.75 to ±45.

**Pole floods** at (±43, 21, -110.5): a base plate, a Ø0.5 pole (24 segments) to Y 35, a yoke, and a 1.6 × 1.2 × 0.8 head tilted 25° down aiming at (0, 50, -148) to backlight the pylons. `WarmLens` lens; no light objects unless chapter 07 has spare slots.

## 14. Figma screen art

### 14.1 File and export

- **File:** "Batcave 322 - Screens and flat art", shared with chapter 04 and the decals. Load the figma-use skill first.
- **Pages:** `Tokens`, `Emblem`, `03 Wall screens`, `03 Console racks holo`, `03 Boot`, `03 Sprites`.
- **Frames:** one per screen, named `<ID>_<PROGRAM>_<W>x<H>`, sized exactly to the CanvasSize (15.2).
- **Layers:** named `<ID>/<layer>`, mapping 1:1 to Roblox ImageLabels. Runtime text goes in `live:` layers: designed in place, hidden on export, drawn as TextLabels in the same box.
- **Export:**
  - PNG @1x, one file per layer. Set the page background to opacity 0 first, or the PNGs come out opaque grey; only `bg` layers are opaque.
  - Maximum 1024 px per side. Sprites go into atlases with 2 px padding and edge extension.
  - Output to `Blender/Batcave322/Comp/tex/screens/B322_scr_<ID>_<layer>.png`.
- **Fallback:** if Figma is unavailable, draw the same layers with PIL and say so.
- **Upload:** via [Local file servers](../../../13%20Tools%20and%20Plugins/Production%20Guides/Local%20file%20servers.md). Store the ids in `ReplicatedStorage.SpiderCombat.BatcaveScreenArt322` (layer → id). Never embed screen art in an FBX.

### 14.2 Palette, type, brightness

| Token | Hex | Use |
|---|---|---|
| void / base / deep | `#04070B` / `#07111B` / `#0B1E30` | blacks, panels, water |
| field / grid / line | `#12385A` / `#16405F` / `#2E7FB0` | S0 field, grids, IDs |
| soft | `#7FBFE6` | streets, secondary text |
| cyan | `#38D2FF` | accents and active items |
| ice | `#BFE6FF` | primary lines and text |
| peak | `#E6F6FF` | at most 2 % of any frame |
| amber / amberDim | `#C98B2B` / `#6E4C1A` | incidents only |

- **No pure white.** No saturation except cyan and amber.
- **Type:** headers in Oswald SemiBold, caps, +6 % tracking (`Enum.Font.Oswald`); data in Roboto Mono Medium (`Enum.Font.RobotoMono`). Integer sizes, no stroke.
- **Common chrome:** 12 px cyan corner brackets, a header strip, an ID tag ("01"-"06") bottom-right, a 4 px safe margin under the bezel lip.
- **Mean luma targets** (Rec. 709, measured on the composited export):

| Screen | Target |
|---|---|
| S0 TACTICAL | 0.36-0.42 |
| S0 BOOT | 0.12-0.18 |
| S1, S2 | 0.18-0.24 |
| C1, C2 | 0.16-0.22 |
| C3, RK, HT | 0.10-0.16 |

S0 must lead every other screen by at least 0.12.

### 14.3 Moderation (stricter than the vault)

- **Banned:** anything domain-like; **any full stop between two letters** (write "SYS STATUS", "MK VII"); "@" and "#"; runs of 7 or more digits; phone-shaped digit groups; CALL, TEXT, VISIT, WWW, DM, FOLLOW; money offers, dating, diet, self-harm words, gambling; real people and real brands (including satellite operators and software logos); and "Target" (write "LOCK ON").
- **Allowed DC marks:** the bat emblem, BATCOMPUTER, GOTHAM, WAYNE, WAYNETECH and the districts in 14.5. No villain names.
- **No usernames on any screen.**
- **Lint:** dump every text node and every scripted string to `tex/screens/strings.json`. `Comp/scripts/mod_lint.py` fails on `[A-Za-z]\.[A-Za-z]`, `@`, `#`, `\d{7,}`, `\d{3}[-\s]\d{3,4}` or a banned word. Then check every PNG by eye before upload.

### 14.4 Bat emblem

Component `Emblem/Bat322`, 512², our own vector drawing of DC's bat: wide wings, three scallops per wing, short ears. Layers:
- `fill` (ice);
- `glow` (24 px blur, cyan 40 %, exported separately);
- `edge` (2 px, peak 60 %).

Chapter 04 reuses it for the turntable floor and tunnel crown; whoever draws it first, the other reuses it.

### 14.5 S0 TACTICAL: Gotham map (1024 × 576)

Our own invented Gotham, not a copy of any published map.

**Header** (y 0-36): emblem mark, "GOTHAM CITY" (Oswald 22, ice), "TACTICAL OVERVIEW" (16, cyan), `live:clock` "02:47:13".

**Map viewport** (x 16-760, y 44-528):
- Land: OLD GOTHAM (the main island, split by a two-branch river), THE NARROWS (a western island), GOTHAM HARBOR, ROBINSON PARK, DIAMOND DISTRICT, OTISBURG, BURNLEY, and three bridges.
- Drawing: shores 1.5 px ice; water `deep`; land `field` at 60 %; streets 1 px soft at 55 %; avenues 2 px ice, including two diagonals; dense blocks `#1E5A80`; grid references A-H and 1-6.

**Right column** (x 776-1008):
- "ACTIVE INCIDENTS" with `live:count` "03" (Oswald 48) and four rows ("INCIDENT 14 · GRID D6 · ALARM");
- "PATROL STATUS" with three bars;
- "SIGNAL" with a dial whose needle is its own layer.

**Bottom strip:** `live:ticker` cycling "PATROL ROUTE UPDATED", "SIGNAL TRIANGULATED GRID D6", "BRIDGE CAMERA 4 ONLINE", "RAIN 60 PCT TONIGHT", "HARBOR SENSOR SWEEP COMPLETE", "ALL UNITS NOMINAL".

| Layer | Size | Motion |
|---|---|---|
| `bg` radial field, faint hex | 1024×576 opaque | static |
| `grid` 32/128 px lines | 512² tile | drift 4 px/s, parallax ±10 px |
| `map` | 1024×576 | parallax ±4 px, focus zoom |
| `sweep` 40° cyan wedge | 512² | rotates 45°/s |
| `markers` atlas (incident, patrol, signal, lock-on, home bat; 4 pulse frames each) | 256² | 7 instances |
| `hud` chrome, compass, scale "0 - 1 KM" | 1024×576 | static |
| `scan` 1 px line at 18 % | 4×4 tile | static |
| `roll` 6 % band | 1024×64 | down every 6 s |
| `glass` sheen + 20 % vignette | 1024×576 | static |

**Markers:**
- 3 amber incidents, pulsing every 2.4 s.
- 2 cyan patrols gliding along street polylines at 6 px/s.
- 1 signal diamond, pulsing every 3.2 s.
- An unlabelled home bat at the lower-left edge, outside the city. A comet dot runs a 3-segment route from it to an incident every 5 s.

**Focus event** every 60 s:
1. Zoom 1.0 → 1.25 over 3 s towards an incident.
2. Lock-on brackets close in 0.4 s.
3. A card slides in: "INCIDENT 14", "ALARM TRIGGERED", "RESPONSE EN ROUTE".
4. Hold 6 s, then reverse.

### 14.6 Wall screens

**S1L PERSONS OF INTEREST** (910 × 1024): the criminal database.
- A scrolling grid of 20 anonymous cards (210 × 220, 4 columns, 12 px/s on a seamless double strip). Each card has a head-and-shoulders silhouette (fill `#1E5A80`, 1 px ice rim), "SUBJECT 01"-"SUBJECT 20", a status pill ("AT LARGE" amber, "IN CUSTODY" cyan, "UNKNOWN" line) and a 5-segment threat bar.
- Eight original base silhouettes (hood, short hair, long hair, brimmed hat, bald, cap, ponytail, helmet), mirrored and varied. **No faces.**
- A highlight hops to a random card every 3.5 s.
- A detail panel (y 776-1008) shows the selected silhouette under a scan line, with live fields "ALIAS UNKNOWN", "LAST SEEN GRID D6", "STATUS AT LARGE".

**S1R SUIT SCHEMATIC** (910 × 1024).
- On a blueprint grid: an 8-frame turntable of chapter 05's suit as a wireframe (atlas 4 × 2 of 256 × 512, rendered in Blender, 17.4), shown at 410 × 820.
- The turntable steps every 1.5 s with a 0.4 s crossfade.
- A scan plane sweeps down and up over 2.6 s each way.
- Five callouts ("COWL SENSOR ARRAY", "GAUNTLETS", "CHEST PLATE", "UTILITY BELT", "BOOTS MAG GRIP") blink in sequence. Their integrity values jitter ±1 every 3 s; the footer reads "INTEGRITY 97 PCT".

**S2C AUDIO ANALYSIS** (1024 × 224).
- Left: "SOURCE CHANNEL 3" and "VOICE PRINT SEARCHING", with typed dots.
- Middle: a spectrogram strip scrolling at 30 px/s.
- Right: a tileable oscilloscope wave scrolling at 90 px/s, and a 16-bar meter of Frames driven by a sum of sines at 15 Hz.

**S2L SATELLITE TRACKING** (1024 × 448).
- A dot-matrix world map with two dashed sine ground tracks. A satellite icon runs track 1 every 90 s, trailing a pulsing footprint.
- Panel: "SAT 2 PASS 14", "ELEVATION 38 DEG", "UPLINK STABLE", 5 signal bars and `live:countdown` "NEXT PASS 06:12".

**S2R CAVE SENSOR NETWORK** (1024 × 448): the cave watching itself.
- A line plan of **this map** (deck, causeway, terrace, gantry, turntable, driveway, tunnel, vault, penny ledge, waterfalls, abyss) at **px = 24 + (X + 200)·1.2, py = 20 + (Z + 190)·1.2**.
- 12 sensor nodes pulse in turn. Up to 12 pooled anonymous blips track the characters inside the map at 2 Hz.
- Panel: "HUMIDITY 94 PCT", "TEMP 11 C", "WATER FLOW HIGH", live "MOTION CONTACTS 03", "SEISMIC NOMINAL", and a scrolling seismograph.

### 14.7 Console, racks, holo

- **C1 SYSTEM STATUS** (512 × 288):
  - four random-walking bars: "CORE TEMP 41 C", "POWER 100", "STORAGE 72", "NETWORK 18";
  - a 6-line log typing a line every 1.8 s ("SYNC OK", "BACKUP 3 OF 12 COMPLETE", "THERMAL NOMINAL", "ENCRYPTION KEYS ROTATED", "SECTOR 7 VERIFIED", "UPLINK HEARTBEAT OK");
  - a cursor blinking at 1.6 Hz.
- **C2 VEHICLE BAY** (512 × 288): a Batmobile side outline (from BM257, 17.4) with a scan every 4 s; "TURNTABLE LOCKED", "TUNNEL CLEAR", "ARMOUR 98", "FUEL 100"; four tyre rings; a turntable dial turning at 6°/s.
- **C3 INPUT DECK** (512 × 128): a faint key-legend grid, a fingerprint pad (original ridge art) scanned every 5 s, and "READY".
- **RK** (1024 × 472): six LED windows aligned to the cabinet recesses, each a 2 × 14 dot matrix stepping a 4-frame sprite at 4 Hz with its own phase (mostly cyan, rare amber). Mini screens "NODE 2" and "NODE 5" with live load bars.
- **HT** (1024 × 597): a circular 560 px district map rotating at 9°/s (the circle stays inside its square, so no clipping is needed) inside a static ring HUD reading "DISTRICT VIEW".
- **HS1/HS2** (512² each): building contours at two heights, cyan 1.5 px with 25 % fill, transparency 0.25 / 0.45, rotating in sync with HT.

### 14.8 BOOT (6.0 s)

Plays when the screens first stream in, and every 5 minutes while the camera is within 320 studs. The console screens follow 0.5 s later.

| t (s) | S0 | S1/S2 |
|---|---|---|
| 0-0.35 | a cyan line expands from the centre on void | same |
| 0.35-1.2 | the line opens into base; scanlines | typed "INITIALISING", "CORE 1 OK", "CORE 2 OK" |
| 1.2-3.2 | emblem fades in, scale 0.9 → 1.0, glow 40 %; bar fills; "SYSTEM CHECK" → "SECURE CHANNEL OPEN" | "BATCOMPUTER ONLINE" |
| 3.2-4.0 | hold; one roll bar passes | hold |
| 4.0-5.0 | emblem shrinks to the header mark; the map wipes in | content fades in |
| 5.0-6.0 | HUD slides in; markers pop 80 ms apart | programs start |

**Photosensitivity:** fades and wipes only, no element blinks faster than 3 Hz, and no brightness change over 15 % on anything larger than 10 % of a screen.

## 15. Screens in Roblox

### 15.1 Carriers and SurfaceGuis

**Carriers:** Parts `Scr_<ID>` in `TrainingGrounds.Computer.Screens`, built by the integrator from `out/B322_Comp_screens.json` (the exact transforms in 7.1).
- They are not imported meshes, so the importer's 100× scale and 180° yaw never touch them.
- SmoothPlastic `#04070B`; RK, HT and HS1/HS2 have Transparency 1.
- CanCollide, CanTouch, CanQuery and CastShadow all false.
- Attributes `Screen322 = true` and `Program`.

**SurfaceGuis** live **under the carriers in workspace**, with their `bg` and `hud` layers already set. The screens look right even before the script runs (or if it fails); the script only animates them.
- Settings: `Face` per 7.1, `SizingMode` FixedSize, `LightInfluence` 0, `MaxDistance` 650, `ClipsDescendants` true, `AlwaysOnTop` false.

| ID | CanvasSize | Brightness |
|---|---|---|
| S0 | 1024×576 | 1.30 |
| S1L, S1R | 910×1024 | 1.00 |
| S2C | 1024×224 | 1.00 |
| S2L, S2R | 1024×448 | 1.00 |
| C1, C2 | 512×288 | 0.90 |
| C3 | 512×128 | 0.80 |
| RK | 1024×472 | 0.80 |
| HT | 1024×597 | 1.00 |
| HS1, HS2 | 512×512 | 1.00 |

With chapter 07's Bloom threshold of at least 1.2, only S0's brightest ice strokes bloom faintly. That is "brightest", not "blinding".

### 15.2 Animation techniques

- **Scroll:** two copies inside a clipped Frame, positions rounded to whole pixels (as in the Metropolis screens).
- **Sprite frames:** step `ImageRectOffset` (LEDs, suit turntable, marker pulses).
- **Blink:** `(floor(t·hz + phase) % 2)`, no tweens.
- **Scanlines:** a 4×4 tile with `ScaleType.Tile`. The **roll bar** is one ImageLabel moved down.
- **Parallax:** per screen, `p = clamp(dot(cam − face, right) / dist, −1, 1)` (and the same with `up`). `grid` moves −10·p px, `map` −4·p px, `hud` 0, smoothed by lerp 0.1 per tick. Walking past a screen makes it look deep.
- **Typewriter:** `TextLabel.MaxVisibleGraphemes`. Live text is written only when the string changes.
- **Rotation:** `ImageLabel.Rotation` (sweep, holo).
- **Glitch** (S0 only): every 45-75 s, for two ticks, `map` shifts ±6 px horizontally. No flash.
- **Live data:** the S2R blips and contact count read character positions inside the map bounds at 2 Hz, with no names.

### 15.3 Scheduler

A single LocalScript `BatcaveComputer322` in StarterPlayerScripts owns everything: screens, crane idle and the loop sounds.
- One Heartbeat connection. Every Instance is created or found at start-up; nothing is allocated per tick.
- Missing carriers warn once and are skipped.

```lua
local function rateFor(dist, facing)
	if dist > 320 or facing < -0.1 then
		return 0
	elseif dist > 90 then
		return 12
	end
	return 30
end
```

Spawn (about 230 studs away) runs at 12 Hz, the terrace at 30 Hz. Beyond 650 studs, or while the local character is outside the TrainingGrounds bounds, everything pauses.

### 15.4 Budgets (screens)

| Item | Budget |
|---|---|
| SurfaceGuis | 13 |
| GuiObjects | ≤ 260 total (S0 ≤ 60, others ≤ 25 each) |
| Live TextLabels | ≤ 40 |
| Unique screen images | ≤ 24, all ≤ 1024², about 24 MB GPU |
| Script CPU | ≤ 0.3 ms per frame mean on the terrace, ≤ 0.08 ms at Spawn (MicroProfiler label `BatcaveComputer322`) |

### 15.5 Quality tiers

Read `SavedQualityLevel`; Automatic counts as High. Decoration goes before information.

| Tier | What changes |
|---|---|
| High (7+) | everything on |
| Mid (4-6) | roll bar, parallax, glitch and holo slices off; motes halved |
| Low (≤ 3) | update rates halved; tray Beams and floor pool off |

S0's map, markers, sweep and all main content always stay on.

## 16. Lighting, VFX and audio hooks (request to chapter 07)

### 16.1 Lights (5, one shadowed)

| ID | Type and place | Colour | Brightness | Range | Other |
|---|---|---|---|---|---|
| L1 ScreenWash | SurfaceLight, `Scr_S0` Front | `#A8DBFF` | 1.4 | 30 | Angle 80, **Shadows on** (the chair throws its shadow forward) |
| L2/L3 Lamps | PointLight at the hubs (±42.5, 62, -132.6) | `#FFE9CC` | 1.0 | 30 | warm key for faces on the terrace |
| L4 Holo | PointLight (24.5, 25.5, -122.5) | `#38D2FF` | 0.6 | 10 | |
| L5 CraneSpot | SpotLight at the head (24.5, 32.4, -122.5), facing -Y | `#DDEBFF` | 1.1 | 16 | Angle 50 |

Optional L6: a rack glow PointLight (`#38D2FF`, 0.35, range 12), only if there is a spare slot. Positions go to `out/B322_Comp_lights.json`.

### 16.2 Beams and particles

All Beams use LightInfluence 0.

| Effect | Count | Setup |
|---|---|---|
| Floor pool | 1 | flat on the alcove floor, (0, 23.06, -158) → (0, 23.06, -146), width 30, `#A8DBFF`, LightEmission 0.6, Transparency 0.82 → 1 |
| Pylon washes | 4 | flat against each pylon face, from the uplights (Y 21.5) to Y 46, width 3 → 4.5, `#FFE9CC`, Transparency 0.75 → 1 |
| Tray pulses | 2 | under the grates, dotted texture, TextureSpeed 1.2, `#38D2FF`, width 0.5 |
| Holo column | 1 | FaceCamera, Y 24.4 → 27.8, width 5.6 → 4.8, rising scan texture (TextureSpeed 0.4), Transparency 0.55 → 1 |
| Holo motes | 1 emitter | Rate 8, Lifetime 1.5-2.5, Size 0.08-0.15, rising 0.6, LightEmission 1, `#38D2FF`, ≤ 20 live |

Verify flat-Beam orientation in Studio.

### 16.3 Audio

- **Loops:** `Comp_Hum` at S0 (Volume 0.22, RollOff 12-90) and `Comp_RackFans` at the racks (0.12, 8-45).
- **One-shots:** data chirps every 18-40 s within 60 studs (0.12), the boot sweep within 120 (0.2), and a crane servo tick when the head reverses (0.08).
- One owner, the script; 1.5 s fades on map enter and exit; a generation token so a late callback never restarts a stopped loop.

## 17. Headless Blender build

### 17.1 Setup

- Work only in `Blender/Batcave322/Comp/` (`scripts/`, `out/`, `tex/`).
- Command: `"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python scripts/<x>.py -- <args>`.
- Never use the live Blender MCP; never touch Studio.
- Reuse `Blender/props_lib.py` (box, bevel, lathe, tube, solidify, join, export).

**Scripts:**
- `comp_common.py`: naming, material keys, arc helpers, triangle counter.
- One per area: `build_terrace.py`, `build_alcove.py` (it also writes the cutter), `build_screens.py` (it also writes `screens.json`), `build_console.py`, `build_pylons.py`, `build_racks_cables.py`, `build_crane_holo.py`, `build_rails_floods.py`.
- `export.py` (FBX, manifest, collision, lights), `render_previews.py`, `render_wire.py`, `mod_lint.py`.

### 17.2 Objects (`B322_Comp_<Thing>_<Material>`, each < 10k tris)

| Object | Tris | Object | Tris |
|---|---|---|---|
| Deck_SteelPlate | 2,000 | Pylons_SteelBrushed | 3,400 |
| Deck_SteelBeam | 3,200 | Pylons_SteelBeam | 2,400 |
| Accents_LEDCyan | 700 | Lamps_SteelBeam | 700 |
| Dais_SteelPlate | 400 | LampGlobes_LEDCyan | 3,500 |
| Dais_SteelBeam | 600 | Racks_SteelBeam (with tray channels) | 2,800 |
| Alcove_SteelBeam | 2,400 | Trays_SteelGrate | 150 |
| Organ_SteelBrushed | 1,300 | Cables_RubberBlack | 2,400 |
| Halo_LEDCyan | 900 | Crane_SteelBeam | 1,900 |
| Screens_SteelBeam | 3,800 | Crane_SteelBrushed | 900 |
| Cabinets_SteelBeam | 600 | CraneHead_SteelBrushed | 350 |
| Console_SteelBeam | 2,000 | CraneLens_LEDCyan | 60 |
| Console_RubberBlack | 800 | Holo_SteelBeam | 900 |
| Console_SteelBrushed | 300 | Holo_ScreenGlass | 40 |
| Chair_SteelBrushed | 1,000 | Rails_SteelBrushed | 1,400 |
| Chair_RubberBlack | 1,200 | Floods_SteelBeam | 450 |
| | | WarmLens_LEDCyan | 80 |

**Total: 31 MeshParts, 42,630 tris** (cap 45,000; 2,370 reserve).

### 17.3 Technique

- **Edge profiles:**
  - plates: bevel 0.06, 2 segments;
  - beams and housings: 0.12, 2 segments, plus a Weighted Normal modifier;
  - brushed parts: 0.04;
  - architecture: auto-smooth 35°.
- **Curved parts:** 24+ segments on every cylinder and sphere (32 on the hubs, pedestal and desk arc); the silhouette is checked flat-black.
- **Normals:** recalculated outward; every sheet has real thickness; previews render with backface culling on.
- **UVs:** padding 8 px at 1024 (vault).
- **Export:** FBX in local-map position, `axis_forward='-Z'`, `axis_up='Y'`, mesh only, `mesh_smooth_type='FACE'`, embedded textures (`path_mode='COPY'`, `embed_textures=True`). Output `out/B322_Comp.fbx`.
- **Checks:**
  - `Blender/Metro186/tools/fbx_truth.py` writes truth sizes.
  - `Blender/HoJ187/zfight_check.py` runs on the FBX alone **and** together with chapter 02's causeway top and chapter 01's alcove rock chunk. Target 0 ZFIGHT, 0 NEAR.

### 17.4 Wire renders for screens

`render_wire.py` renders, with Workbench flat and Freestyle 1.5 px white lines on a transparent background:
- chapter 05's suit at 8 yaw steps (256 × 512 each, packed 4 × 2);
- the BM257 Batmobile from `Blender/Batman257` (side view, 400 × 140).

The Figma builder tints and lays them out.

## 18. Materials

Keys are the master's shared sets:
- `SteelPlate`: deck, dais, panels.
- `SteelBeam`: girders, housings, desk, racks, crane box arms.
- `SteelBrushed`: pylon faces, rails, chair shell, joints.
- `SteelGrate`: alpha-cut tray covers only.
- `RubberBlack`: cables, upholstery, keys.
- `ScreenGlass`: holo glass.
- `LEDCyan`: every Neon object, with its colour set per object in the manifest (cyan `#38D2FF`, ice `#9CC9E6`, warm `#D8CCB4` / `#CFC3AE`, lens `#D6E6F2`).

**Texel density:**
- deck: 32 px/stud;
- dais, pylons, housings: 64;
- console and chair: 128 (512 sets).

**Variation and wear:** roughness varies at plate and panel scale (vault), with wet-looking low-roughness streaks near the rock contacts. Grime in seams belongs in the base colour as material colour; **no baked light or AO in base colour**. Screen art stays out of PBR entirely.

## 19. Collision (`out/B322_Comp_collision.json`)

All visual meshes have CanCollide false. Boxes are `{name, centre, size, ry, pitch}`: pitch = Orientation.X, and with ry 0 a pitched box rises towards -Z.

| Name | Centre | Size | ry / pitch |
|---|---|---|---|
| Deck | (0, 20.4, -128) | 90, 1.2, 40 | |
| DaisBack | (0, 22, -142.5) | 67, 2, 11 | |
| DaisFront | (0, 22, -131.2) | 36, 2, 11.6 | |
| AlcoveFloor | (0, 22, -155) | 56, 2, 14 | |
| StepsFront (ramp) | (0, 21.576, -124.065) | 24, 1, 4.4 | 0 / 32 |
| StepsSideW, StepsSideE | (±26, 21.576, -135.665) | 10, 1, 4.4 | 0 / 32 |
| RailW, RailE | (±44.8, 23, -122.5) | 0.4, 4, 29 | |
| RailSW, RailSE | (±27.875, 23, -108.2) | 34.25, 4, 0.4 | |
| PylonW, PylonE | (±42.5, 60.5, -142.5) | 18, 79, 11 | |
| ScrS0 | (0, 38.5, -160.8) | 33.2, 31, 1.8 | |
| ScrS1L, ScrS1R | (±22.55, 38.5, -153.73) | 17.2, 31, 2 | ±51.8 (L +, R −) |
| VoidSealW, VoidSealE | (±30.5, 39, -147) | 6, 32, 4 | |
| DeskC | (0, 24.4, -141.6) | 7.2, 2.8, 2.6 | |
| DeskW, DeskE | (∓4.72, 24.4, -139.01) | 5.0, 2.8, 2.6 | ±57.5 (W +, E −) |
| Chair | (0, 25.5, -135.8) | 3, 5, 3 | |
| Racks | (-42.4, 25, -128) | 3.2, 8, 16 | |
| Holo | (24.5, 22.7, -122.5) | 10, 3.4, 6 | |
| FloodW, FloodE | (±43, 28, -110.5) | 0.8, 14, 0.8 | |

The crane, cables, lamps and organ have no collision (all overhead). Chapter 08 decides grapple and void behaviour near the pylons and header.

## 20. Budget summary

| Item | Budget |
|---|---|
| Triangles | 42,630 of 45,000 |
| MeshParts | 31 |
| Carrier Parts | 13 |
| Lights | 5 (1 shadowed) |
| Beams | 8 of the map's 60 |
| ParticleEmitters | 1 (≤ 20 live) |
| Looping sounds | 2 |

## 21. Previews

Render Eevee previews at 1920×1080 with a 70° vertical FOV, haze approximated, screens as emission planes showing the real PNGs, and backface culling on. The integrator repeats them in Studio.

| Shot | Camera (local) | Looks at | Compare with |
|---|---|---|---|
| P1 Spawn | (0, 8.5, 70) | (0, 36, -150) | ref4 (centre 62 % crop) and ref1 centre |
| P2 Terrace arrival | (0, 26.5, -110) | (0, 38, -160) | ref1 alcove |
| P3 Operator | (0, 27.2, -135.6) | (0, 36, -160) | screen legibility |
| P4 Crane three-quarter | (34, 27, -112) | (-6, 32, -150) | ref3 right |
| P5 Front orthographic | from +Z | whole zone, R6 dummies at the chair, the steps and the racks | scale |

Save the shots as `out/comp_P*.png`, place each beside its reference, and record the honest gaps in `out/SELF_GRADE.md`.

## 22. Acceptance checklist

**Composition**
1. In the Studio Spawn shot, the screen composite is horizontally centred within ±2 % of frame width, and the chair back reads as a silhouette against S0.
2. The **mean luminance of S0's rectangle is the highest of any 100×100 px window** in the frame, by at least 15 %, and no S0 pixel is pure white (255,255,255).
3. The ref4 centre crop shows a composite of about 2:1, a 2×2 globe cluster on each pylon above and outside it, the LED halo, and the causeway stairs leading up.
4. The cluster spacing ÷ S0 width measures 2.4-3.0 in the screenshot.
5. From P2 every screen is fully visible; from P3 every label on S0, S1 and S2 is readable at 1080p.

**Geometry**
6. All coordinates in 4.2 and 7.1 are within ±0.05; the carriers match `screens.json`.
7. Interfaces: the newels sit at (±10.75, 21, -108.2), the arrival is flush, and the I-02b sight line is clear in P1.
8. 0 ZFIGHT and 0 NEAR on `B322_Comp.fbx` and on the merged neighbours check; no coplanar faces (spot-check the trays at Y 20.94, the glass at Y 24.2, the fascia lip at Y 21.08).
9. No back-face holes from any walkable point, the dais wings or the arrival.
10. No faceted silhouette on the globes, chair, desk arc, pole, hubs or cables in flat-black renders.
11. 31 MeshParts and at most 45,000 tris; every object under 10k.

**Screens and art**
12. All 13 SurfaceGuis render with the right face, upright, and fill their bezel opening with no gap.
13. `mod_lint.py` passes on `strings.json`; every PNG has been checked by eye; no usernames anywhere.
14. Every Figma export meets its luma target (14.2).
15. BOOT plays in sync; no element blinks faster than 3 Hz.
16. Script CPU is within 15.4 (MicroProfiler capture saved); no per-frame allocation (stable memory over 10 minutes); screens pause outside the map.
17. Quality tiers drop decoration only.

**Light and sound**
18. The lights match 16.1, the Neon colours match the manifest, nothing clips to white, and the Bloom threshold is at least 1.2.
19. A dark-costumed R6 at the dais steps is readable from P2 (warm key on the face, screen rim behind).
20. Loops fade on map exit and never double-play after a respawn.

**Gameplay**
21. Walk the deck, steps, dais, wings and alcove floor: no snags; the service void is unreachable; railings stop walking off.
22. Receipts are written, previews are beside their references, and SELF_GRADE is honest.
23. The owner says the computer is spot on.
