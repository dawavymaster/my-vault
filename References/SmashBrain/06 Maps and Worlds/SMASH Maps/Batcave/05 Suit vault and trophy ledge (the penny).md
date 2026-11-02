---
title: "05 Suit vault and trophy ledge (the penny)"
tags: [maps, batcave, training-grounds, brief, suit-vault, penny, blender, figma, collision]
date: 2026-10-21
status: production-brief
---
# 05 Suit vault and trophy ledge (the penny)

Related: [Batcave 322 master brief](00%20Batcave%20322%20-%20master%20brief.md) · [chapter 02](02%20Platforms,%20stairs,%20trusses%20and%20railings.md) · [chapter 07](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [chapter 08](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md)

**Owner:** the Vault builder, working only in `Blender/Batcave322/Vault/` and `Blender/Batcave322/Penny/`. Never touch Studio.

**Coordinates:** local, in the master's system: X east, Y up, **-Z north**. **θ** is the angle in degrees right (+) or left (-) of a preview camera's centre line.

> **Layout revision (2026-10-21).** This chapter follows the lead's blockout, recorded in [master brief section 15](00%20Batcave%20322%20-%20master%20brief.md) and `Blender/Batcave322/Blockout/out/BLOCKOUT_NOTES.md` (P7, P10). Where they differ, these values override the master's original table:
> - **Vault (L4):** floor at Y -1; landing x 80..96, z 58..76 at Y 3; a 4-riser stair at x 84..96, z 76..82.4.
> - **Pod row:** z 101, refined in 2.3 so the stair foot stays clear.
> - **Penny:** Ø 24 at (-135, 30, -55), reached by the Y-15 west bridge.
> - **Superseded:** chapter 02's older interface lines (vault door z 57..69, penny landing z -46.6..-32.6).

## 0. Intent

Two quiet side rooms, both outside the clean fighting zone:

- **Part A, the Suit Vault (south-east).** Ref2 in our own geometry. From a landing you look down a short stair, over a railing, at five glass pods holding the game's own Batman suits. Gadget boards, a workbench, screens and hard cases fill the room, with rock behind a steel frame.
- **Part B, the Trophy Ledge (north-west).** A 24-stud copper penny on a rock outcrop over the abyss, under a warm shaft, with waterfalls behind it. It is the cave's only warm hero colour (master 5.2) and the left-edge anchor of ref1 and the Spawn view.

Dense detail suits places players stop and inspect, but it must never leak into the deck's sight lines ([Clutter clusters that leave movement and target silhouettes clear](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md); [Reserving camera space inside detailed architecture](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md)).

## 1. References and receipts

Open both images with the Read tool, together with `Blockout/out/compare_vault.png` and `compare_west.png`, before modelling and before every review.

**Ref2 (`bc_ref2_suit_vault.webp`, 1920 × 908).** An elevated corner view down into a steel room cut into rock. Section 2.3 maps each element onto our plan, left to right: landing rail and stair, cases, monitor, pods, workbench, cart and cabinet, gadget boards, X-bay, screen post, and the big near pod.

**Ref1 (`bc_ref1_platforms_penny_waterfalls.webp`), left edge (x 30–130, y 250–420 of 1170 × 658).**
- A copper disc seen obliquely, cut off by the frame edge: a darker rim and lighter worn copper.
- It stands on its own platform, with a dark steel box at its foot and a small light at the platform edge.
- Waterfalls fall immediately to its right and behind it.

**Receipts.** Write one line per object group in `Blender/Batcave322/out/RECEIPTS.md`, for example `ref2, right third, nearest pod: stepped base, glass, cyan ring, cap hood, keypad on its right -> B322_Vault_Pod_* kit as P5`. Receipts record what you actually looked at ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)). Never copy the Telltale logo or any reference text.

---

# Part A: the Suit Vault

## 2.1 Footprint and interfaces

| Item | Value |
|---|---|
| Annex footprint | x 80..150, z 58..118 |
| Vault floor | top **Y -1.0** (slab Y -2.2..-1.0), walkable inside the frames |
| Entrance landing (L4) | x 80..96, z 58..76, top **Y 3.0** |
| Stair (L4) | x 84..96 (**12 wide**), z 76..82.4, descending south. Risers of 1.0 at z 77.6, 79.2, 80.8 and 82.4; treads 1.6 |
| Frame inner faces | west **x 83.5**, east **x 149**, south **z 117** |
| Trusses | E–W Warren trusses at **z 70, 88, 106**: bottom chord **Y 30**, top Y 33.5. N–S purlins at x 95, 115 and 135 |
| Rock skins | east x 151..158, south z 119..126, up to Y 48. The brow overhang (Y 36..48) reaches x 118 / z 90 |
| Deck bridge (**chapter 02**) | x 70..80, **z 62..76**, Y 3; lands on the landing |
| North edge (z 58) | railed; the turntable lies 17 studs across the void |

**Interfaces.**
- **Chapter 02** owns the bridge and its KJ joint cover. Import `Blender/Batcave322/Struct/scripts/b322_kit.py` read-only for the railing and truss sections ([Reusable world kits with controlled local variation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reusable%20world%20kits%20with%20controlled%20local%20variation.md)).
- **Chapter 01** owns the shell. Our rock skins sink at least 0.3 into it.
- **Chapter 07** owns the light values (hooks in 2.12).
- **Chapter 08:**
  - west of x 82.5, nothing rises above Y 3.1 except railings up to Y 6.5 (its camera margin);
  - the entrance is at least 12 wide;
  - aisles are at least 8 wide.

## 2.2 Entrance, landing, stair and the foreground railing

**From the deck.** The west face must read **calm, regular and dark: glints, no glare.**
- **West frame** at x 82.5..83.5:
  - a solid wainscot to Y 7;
  - above it, open X-braced bays up to Y 30, so the pod rings show through.
- **Portal opening** at z 62..76 (14 wide), Y 3..15:
  - jambs 1.2 × 12 × 1.4; header at Y 15..16.8;
  - one Neon cyan strip, and a Figma plate (bat glyph and chevrons, **no text**).
- **Lights:** none aims west ([Dark-map character separation without glowing avatars](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)).
- **Brightness rank:** the vault is a local-doorway landmark. It stays dimmer than the computer wall in the Spawn view ([Landmark hierarchy from skyline to local doorway](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md)).

**Landing (L4).**
- A solid steel platform, x 80..96, z 58..76, from the floor up to Y 3. SteelPlate top; the fascia carries chapter 02's LED dashes.
- **Route:** arrive heading east, then turn right down the 12-wide stair at the landing's south edge. The stair is in view from the moment you arrive ([Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md)).
- **Stair foot:** keep x 84..96, z 82.4..90.4 clear.

**Railings** (`b322_kit` profile):
- the north abyss edge, z 58, over x 80..149;
- the landing's west edge outside the bridge mouth (z 58..62);
- the landing's east edge, x 96 (z 58..76);
- the short south edge, z 76 (x 83.5..84);
- the stair's two handrails, x 84 and x 96, descending.

**From the preview camera** at (90, 8.5, 60), standing on the landing:
- The x 96 rail rises from the lower left (θ -26°) to the frame centre (θ +9°).
- The stair's east handrail then drops to the right (θ +9° to +15°). That is ref2's foreground pattern.
- The line of sight to the hero pod passes between the two handrails, so no rail crosses the suit.

## 2.3 Plan and preview frame map

**Camera.** At **(90, 8.5, 60)**, eye height on the landing, 9.5 studs above the vault floor, so it looks down into the room as ref2 does. Look-at **(120, 1, 112)** (master 15.4): heading 60° (SSE), pitch -7.1°.

**The table.** θ values are for Studio FOV 70 at 16:9 (frame edges at ±51°). The lead's recommendations ([BLOCKOUT_NOTES](../../../../Blender/Batcave322/Blockout/out/BLOCKOUT_NOTES.md) P10) are kept except where marked "refined". The lead's near pod at (86, 88) stood 0.4 from L4's stair foot, so it had to move.

| Object | Base (x, y, z), facing | θ (ref2) |
|---|---|---|
| Case stack C1 | (145, -1, 72) | -48 (-43..-37) |
| Wall screens W1, on the east frame | (148.6, 8.5, 75), faces W | -46 (-42..-34) |
| Bench B1, long axis ENE (ry 30°). Refined: 3 east of the lead's (111, 75) to clear the stair foot | (114, -1, 75) | -39..-14 (-35..-12) |
| Pod P1, east wall (in the lead's second screen slot) | (143.4, -1, 89), faces W | -32 (-30..-22) |
| Cart | (128, -1, 92), ry 10° | -20 (-19..-14) |
| Pod P2 | (135, -1, 101), faces N | -18 (added) |
| Locker column, SE corner | (146.5, -1, 115.3) | -16 (-19..-14) |
| Gadget board G1 (refined from x 125) | (126, -1, 103.5), faces N | -10 (-14..-4) |
| Grate A, 6 × 4 | (113, -1, 89) | -8 (-12..+3) |
| Case stack C2 (pale) | (108, -1, 84) | -7 (-10..+3) |
| Pod P3 (refined from x 115) | (117, -1, 101), faces N | -3 (-3..+6) |
| Gadget board G2 (refined from x 105) | (108, -1, 103.5), faces N | +8 (+8..+17) |
| Pod P4, in the X-bay x 88..112 (refined from x 95) | (99, -1, 101), faces N | +18 (+17..+28) |
| Screen post W2, behind and between P4 and P5 | (93.5, -1, 103.5), faces N | +25 (+29..+32) |
| Grate B, 5 × 6, at the stair foot | (90, -1, 86) | +30 (+12..+28) |
| **Hero pod P5** (refined from (86, 88)) | **(89, -1, 96.5)**, faces N, up the stair | **+32** (+32..+46) |
| Grate C, 4 × 5 | (133, -1, 89) | -26 |
| Twin floodlight F1 (lead) | (128, 28.6, 96), aimed at (118, -1, 96) | -17, 21° up |

**Five pods.** Ref2 shows three, but this brief demands five.
- P1 takes the lead's second screen slot on the east wall.
- P2 and P4 sit between ref2's elements.

**Ref2's near-right cases are left out.** In our plan that corner is the bridge mouth, which must stay clear.

**Clearances** ([Clearance envelopes for walking turning and dashing](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md)):
- Every aisle is at least 8 wide.
- The hero pod's ring clears the stair foot by 0.9.
- Each pod has at least 5 clear in front.
- Behind the row, z 106..117 is a dark service aisle.

## 2.4 Suit pods (kit `B322_Vault_Pod_*`)

**One kit, five placements.**
- The origin is the base centre on the floor. The front (door seam and keypad side) faces local **-Z**.
- Export the kit **once**, at P1. The integrator clones it to P2..P5 from `vault_anchors.json`: one upload ([Texture memory and reuse decisions](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Texture%20memory%20and%20reuse%20decisions.md)).
- Modelling: 48 segments, shade smooth, auto-smooth 35°, real bevels.
- Heights in the table are kit-local; **world Y = local - 1**.

| Part | Spec |
|---|---|
| Floor ring | Ø 10.4 / 8.6, Y -0.05..+0.05: ref2's SteelBeam outline around each pod |
| Stepped base | tier 1 Ø 8.4, Y -0.05..0.50, with six Ø 0.25 puck LEDs at r 3.9; tier 2 Ø 7.6, Y 0.50..0.90; tier 3 Ø 7.0, Y 0.90..1.20, with a glass groove at r 3.24..3.44, 0.15 deep; display disc Ø 4.2, Y 1.20..1.40 |
| Glass | Ø 6.6, wall 0.12, Y 1.05..10.20, with 0.04 clearance to both groove faces |
| Interior | two 0.12 × 0.20 mullions at ±150°; a SteelBrushed back shell (inner Ø 6.1, rear 140°, Y 1.40..9.90); a Ø 0.30 mannequin rod at local z +0.8, Y 1.40..5.60; a downlight disc Ø 4.6 at Y 9.85..9.95 in `#BFE6FF`, which gives the lit interior |
| Cap | collar Ø 7.2, Y 10.20..10.50; **cyan ring** Ø 7.34, Y 10.50..10.70, `#38D2FF`; drum Ø 7.8, Y 10.70..12.00, with 8 ribs and a cyan slot; hood chamfers to Ø 6.4 at Y 12.6; hanger collar 2.0 × 2.0 × 0.8 to Y 13.4 |
| Lifter housing and spine | housing 4.6 × 2.2 × 2.4 at Y 15.0..17.2, 4.0 behind the pod (ref2's inverted-trapezoid hood); 0.9 spine column at local z +4.6, Y 0..15, carrying it |
| Keypad stand | a 0.35 post to Y 3.6, with a 0.9 × 0.7 × 0.25 head tilted 35°, at local (-3.47, 0, -4.14): the **viewer's right** |

**Keypads.** World positions: P1 (139.3, 92.5), P2 (131.5, 96.9), P3 (113.5, 96.9), P4 (95.5, 96.9), P5 (85.5, 92.4). Each face is its own ScreenGlass MeshPart.

**Why the pods are this wide.** A scale-1.2 R6 figure is 4.8 across the arms, so the 6.36 inner diameter leaves 0.78 on each side. The head ends at local 7.4, leaving 2.3 of glass above it. Widen the pods; never shrink the suits.

## 2.5 Mannequins: the game's own Batman suits

The suits are **not modelled in Blender**. Previews use an R6 proxy (6-stud blocks plus a cape plane), which is never exported. The integrator builds the five real display rigs in Studio, in Edit mode.

| Pod | Suit (builder) | Pose (Motor6D C0) |
|---|---|---|
| P1 | Flashpoint Batman (Skin133) | head down 8°, arms out 6° |
| P2 | The Batman Who Laughs (Skin089) | head rolled 8° (the eerie one), arms out 4° |
| P3 | Batman Beyond (Skin133), no cape, matching ref2's centre suit | arms forward 12°, legs apart 5° |
| P4 | New 52 Batman (Skin134) | head turned 10° towards the room, right arm forward 6° |
| **P5** | **Default Batman** | sentinel: head down 5°, arms out 5°, legs apart 4°; it faces straight up the stair at arrivals |

Yellow Lantern Batman is left out: its saturated yellow breaks the colour script. Sources: [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md), [Economy shop and skins](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md).

**Integrator recipe** (Edit mode, never during Play):
1. **Reuse the game's dressing path exactly.** Read `Skin089`, `Skin133`, `Skin134` and their ServerStorage templates ([Hero looks and costumes](../../../05%20Models%20and%20Materials/SMASH%20Production/Hero%20looks%20and%20costumes.md)). The lobby statues ([Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md), `solveJoints188`) and the SkinAtelier mannequins ([Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md)) are the precedents.
2. **Clone and pose.** Clone a clean R6 rig, apply the skin, call `Model:ScaleTo(1.2)`, and pose it through `C0` (`Transform` is not saved).
3. **Strip and anchor.** Delete every script, the Animator and Animate. Anchor every part. Set CanCollide, CanTouch and CanQuery to false.
4. **Keep the Humanoid** (classic clothing needs it) with:
   - `DisplayDistanceType = None`
   - `HealthDisplayType = AlwaysOff`
   - `EvaluateStateMachine = false`
   - `BreakJointsOnDeath = false`
   - `RequiresNeck = false`
5. **Name and tag.** Name each rig `VaultMannequin_P1..P5`, under `TrainingGrounds.Vault.Mannequins`. Give it the attributes `Decor` and `KeepOnRebuild` (both true) and the tag `DecorRig`. Its feet sit at world **Y 0.40**.

**Risk.** Workspace Humanoid scans (AI sensing in [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md), combat registration, void checks, tutorial dummies) could treat a mannequin as a fighter. Chapter 08's scan scope still includes the vault. Before sign-off, grep for these scans and exclude anything tagged `DecorRig`. Any change to combat code gets its own review.

## 2.6 Gadget display boards (kit `B322_Vault_BoardStand_*`)

**Frame.** 0.35 box uprights (kit Y 0..9.6) on splayed skids, with a 6.2 × 0.5 × 0.6 header. Under the header hangs a 5.6-long `#BFE6FF` light bar tilted 30° down: ref2's lit top edge.

**Panels.** Pegboard, 5.6 × 2.8 × 0.15, in tone `#5A616B`. Its holes (Ø 0.10 at 0.33 pitch) exist **only in the maps**.
- Lower panel: kit Y 3.0..5.8, tilted back 6°.
- Upper panel: kit Y 6.2..9.0, tilted back 10° (G1) or 18° (G2).

**Gadgets.** Bevelled meshes 0.06 proud on 0.04 pegs.
- **G1, Batman's in-game kit** (X, C, V, Q):
  - upper panel: three scalloped batarangs (1.2 / 1.0 / 0.8 across), the grapnel gun (1.4) and the batclaw (1.1);
  - lower panel: four gel canisters (Ø 0.35 × 0.9), the gel applicator and six Ø 0.40 smoke pellets.
- **G2:**
  - upper panel: rebreather, sequencer, line launcher and two discs;
  - lower panel: rows of Ø 0.45 pellets and three flash cylinders.

**Shadow-board outlines.** A Figma Decal on each panel face.

## 2.7 Workbench and tablet (`B322_Vault_Bench_*`)

- **Body.** 14.0 long × 4.4 deep × 2.8 high, centred (114, -1, 75). The long axis runs ENE: Roblox ry 30°, so the RightVector is (0.866, 0, -0.5). The top sits at **Y 1.8**, waist height for the scale-1.2 suits.
- **Front (the NNW face, towards the landing):**
  - a 3.0-long drawer pedestal at each end, each with four drawers, 0.06 reveals and slot pulls;
  - a centre panel with two insets.
- **Top.** 0.25 thick, with a 0.15 overhang and a recessed **glass display inlay** (7.0 × 2.6, ScreenGlass).
- **Tablet/folio** on the west end: two 1.3 × 1.0 leaves opened to 160°, standing on 0.05 feet. The pages carry diagrams and scribbles, **no letters**.
- **Bevels.** 0.05 with 2 segments, plus weighted normals, each chosen separately ([Bevel width and weighted normals as separate choices](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)).

## 2.8 Wall screens with suit blueprints

**W1, on the east frame, faces west.** A 9.0 × 3.6 bezel centred (148.6, 8.5, 75).
- North half: the data pane W1B (3.0 × 1.7) above the cowl diagram W1C (3.0 × 1.0).
- South half: the main pane W1A (4.6 × 2.9), showing two suit figures.
- A keyboard shelf at Y 5.5.

**W2, freestanding, faces north.** A 0.4 post up to Y 11.6 carries W2A (2.4 × 1.6, centre Y 10.8) and W2B (centre Y 9.0). A keypad on the post has one dull-amber dot (`#C98B2B`), ref2's red light moved into our palette.

**Build.**
- Every pane is its own ScreenGlass MeshPart with a SurfaceGui: `LightInfluence 0`, `Brightness ≤ 1.2` (the master cap is 1.5).
- After the importer's 180° yaw fix, check that each `Face` still points into the room ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)).

## 2.9 Hard cases, locker and cart

**Case kit** (RubberBlack, base-centre origins): CaseL 3.4×1.4×1.3, CaseM 2.4×1.6×1.7, CaseS 1.7×1.1×1.0, CaseCube 2.3×2.3×2.1, and CasePale (the Cube mesh in SteelBrushed).

Every case has a ribbed lid, latches, a handle and bumpers, with **no labels or brands**. Stacked cases float 0.05 apart.

**Stacks.**
- **C1** at (145, 72), under W1: Cube with M on top (ry 8°), plus S beside it.
- **C2** at (108, 84): Pale with M on top (ry -6°), plus S at (110.6, 83.6). This is ref2's pale stack, clustered with the bench.

**Other props.**
- **Locker:** (146.5, -1, 115.3), 4.5 × 3.0 × 14, with vents and three cyan indicators.
- **Cart:** (128, -1, 92), 2.4 × 1.6 × 3.2, with a tray, a box device and castors.

## 2.10 Floor plates and grates

- **Floor.** SteelPlate in **8 × 8 modules** with real seam grooves (0.08 wide, 0.04 deep), so the flood catches them. A 0.6 border band runs along the frames and the landing as a material region with no height step.
- **Grates.** SteelGrate alpha cutout, 0.13 thick, lying on the floor (Y -1.05..-0.92). Each covers a hole cut in the slab, with a 0.8-deep RubberBlack **pit tray** beneath showing pipe relief.
  - A: 6 × 4 at (113, 89).
  - B: 5 × 6 at the stair foot, (90, 86).
  - C: 4 × 5 at (133, 89).
- **Hazard strip.** One Figma strip along the top nosing of the stair at z 76. This is the master's "very little" amber.

## 2.11 Frames, rock walls, trusses and floodlight

**Columns.** 1.0 box, 0.06 bevels, gussets, 8-bolt flanges.
- West, x 83: z 58.5, 61.4, 76.6, 90 and 104.
- East, x 149.5: z 58.5, 70, 88, 106 and 117.5.
- South, z 117.5: x 88, 100, 112, 124 and 136.

**Upper frame.**
- A ring girder at Y 30 tops all three frames, and the trusses bear on it.
- The wainscot runs to Y 3 on the east and south frames and to Y 7 on the west. Girts sit at Y 12 and Y 22.
- X-bracing (0.4 box) fills the east bay z 58.5..70 above Y 12 (ref2's top-left X), the south bay x 88..112 behind P4, and the west bays.
- Above the wainscot the frame is open, so the rock reads behind the steel.

**Rock skins** (`RockEast`, `RockSouth`, `RockBrow`):
- RockCave, with vertical strata. Wet streaks go in the roughness map only.
- 2–8 studs of dark gap behind the steel.
- They start at Y -6 (hiding the slab edge) and rise into the shell. Normals face the room (master hard rule 4).

**Trusses.**
- 0.8 chords, verticals every 4 studs, 0.5 diagonals.
- A **cable tray** (1.6 × 0.8) hangs 1.5 below the chords, from (146, 28.5, 64) to (92, 28.5, 100). This is ref2's diagonal duct.

**Floodlight F1.**
- A N–S hanger beam at x 128 between the z 88 and z 106 trusses.
- It carries two square heads (1.4 × 1.4 × 1.0, finned) with `#FFF1DC` lenses at (126.5 / 129.5, 28.6, 96), aimed at (118, -1, 96).

## 2.12 Light, VFX and audio hooks (values owned by chapter 07)

The lights are chapter 07's IDs. Their positions are updated here for this layout (07's blockout coordinates assumed the old Y 3 floor).

| Hook | Position | Chapter 07 values |
|---|---|---|
| L20 `VaultFlood` (SpotLight in F1) | (128, 28.4, 96) → (118, -1, 96) | `#F4F1EA`, Brightness 2.2, Range 60, Angle 60, **shadows on** |
| L21 `VaultPodsA` (PointLight) | (108, 7, 95), between P3 and P4 | `#BFE6FF`, 1.1, Range 14 |
| L22 `VaultPodsB` (PointLight) | (137, 7, 93), between P1 and P2 | `#BFE6FF`, 1.1, Range 14 |
| L22b `VaultPodsC` (PointLight) | (89, 7, 90), over the stair foot | `#BFE6FF`, 1.1, Range 14 |

- The pod lights cast no shadows, so they shine through the glass. The glowing details are Neon geometry. There are no particles.
- **Sound:** one loop, `VaultHum`, at (115, 6, 100). Volume 0.2, RollOffMaxDistance 70, silent by the deck centre.

---

# Part B: the Giant Penny and its Trophy Ledge

## 3.1 Placement and interfaces

| Item | Value |
|---|---|
| Ledge (master size) | x -150..-95, z -70..-20, top **Y 15** |
| Steel deck | x -146..-95, z -68..-22 |
| Access (chapter 02) | the level **west bridge, Y 15, x -95..-18, z -67..-57**, from the causeway landing. It arrives at the ledge's east edge. The deck's west-wing stair (x -55..-41) climbs to that bridge |
| Coin centre C (lead) | **(-135, 30, -55)**, **Ø 24, thickness 2.4**, top ≈ Y 42 |
| Front `u` (faces the spawn) | (0.734, 0, 0.679). Roblox `CFrame.Angles(0, math.rad(-132.8), 0)`. In Blender, model it facing +X and rotate Z -42.8° |
| Across `v` | (-0.679, 0, 0.734) |
| Ground origin O_p | (-135, 15, -55) |

**Interfaces.**
- **Bridge seam.** Chapter 02's bridge ends at x -95, where its KJ joint cover spans the seam. Our deck collision reaches x -94.5.
- **Arrival zone** (x -95..-105, z -67..-57) stays empty. From it the coin shows as a 3/4 view (54° off-axis, 36 studs away). Walking south-west brings it face-on.
- **Route.** Two-way, single access, a deliberate dead end ([Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md)).

**Waterfalls (ref1, blockout P13).**
- From the west camera, falls A (-186, 120, -126) and B (-142, 128, -152) stand behind the coin and to its right. From the spawn, fall C (-198, 110, -61) falls directly behind it.
- The west face is **RockWet**. Chapter 06 keeps spray out of the coin's sight lines.

## 3.2 The coin (`B322_Penny_CoinObverse_CopperPenny`, `B322_Penny_CoinReverse_CopperPenny`)

The size is the lead's: **Ø 24.0, thickness 2.4**. That is chunkier than a real cent, which reads better at distance.

| Feature | Spec |
|---|---|
| Edge | plain, **128 segments** (0.004 sag). A 0.04 "mint seam" groove on the mid-plane hides the split between the two objects |
| Rim | r 11.1..12.0, face at ±1.20; 0.08 chamfer, 0.15 inner fillet |
| Field | at ±0.75, 0.45 below the rim face |
| Beading (obverse) | 80 beads, Ø 0.38, at r 10.75, 0.16 proud |
| Groove ring | r 9.9, 0.06 deep, both faces: the "inscription band" with no inscription |
| Relief | at most 0.40 above the field, so the rim protects it |

**Tilt: 12° back** (lead; chapter 07's shaft S5 needs at least 12°).
- Face normal **n = (0.718, 0.208, 0.665)**.
- The lowest point, the bottom-back corner, sits at **Y 18.01** and **1.3 in front of** the centre's ground point.

**Relief.**
1. Grid-fill a disc of radius 9.1 at about 0.10 spacing.
2. Displace it with the Figma heightmap, converted to float and blurred 3 px in PIL so no 8-bit terracing shows. Strength 0.40, mid-level 0.
3. Keep the result as the high-poly, then decimate a copy while preserving its boundary.
4. Bake normals with Cycles, headless, using a 0.05 cage ([Bake cages that avoid detail from neighboring surfaces](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bake%20cages%20that%20avoid%20detail%20from%20neighboring%20surfaces.md)).
5. Stitch the low-poly into the field through a shared loop.

**Smoothness.** Coins are on the owner's never-faceted list ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)). Check the silhouette first with a flat dark material against a bright background. Then check highlight flow under a raking light ([Smooth shading cannot repair a faceted silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md)).

## 3.3 Relief design: stylised, original, moderation-safe

**Obverse.** An **original, generic profile bust** facing the viewer's right, 13 × 9.5, truncated by an arc at r ≈ 9.0.
- Hair in five or six wave lobes; the beard in three masses; a collar and one lapel.
- High points: brow, cheek, beard, lapel.
- **Never trace** a real portrait or coin.

**Reverse.** Two stylised wheat-ear arcs, a plain field, the groove ring and a plain rim.

**Forbidden on the coin, the stand and every texture:** letters, words or numbers (no motto, country, denomination, date or mint mark); exact government marks (no building, shield or seal); anything domain-like. The account already has one warning ([Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md), [Rules for Claude](../../../99%20Vault%20Administration/Rules/INDEX.md)). The bat glyph appears only on the lectern plate.

## 3.4 Stand, cradle, struts and lectern (`B322_Penny_Cradle_*`)

Offsets are in the assembly frame: u is front, v is across, from O_p.

| Part | Spec |
|---|---|
| Stand (lead: 13 × 3 × 7) | 13 (v) × 3 (Y 15..18) × 7 (u -2..+5). It is centred 1.5 in front of the coin axis, so the coin's foot (u +1.3..+3.7) lands on it. Chamfered, with bolted skirt plates |
| Saddle | A U-channel arc in the coin plane, -35° to +35° around the bottom rim. It is **sunk into a slot** in the stand top: the channel floor sits at r 12.05, 0.05 below the coin's lowest point at Y 18.01. Flanges 0.30 thick rise about 1.6 above the stand and reach in to r 11.4, 0.05 clear of both faces |
| Rear struts | Two 0.9 box struts at v ±4. Their feet stand on the deck at u -6 (base flanges, 4 bolts); they rise to a back pad at (u -3.0, Y 35.6). About 20.8 long, leaning 8° from vertical |
| Back pad | An 8 × 0.8 × 0.5 curved bar with a 0.15 RubberBlack pad, 0.05 clear of the coin |
| Lectern | At u +7 = (-129.9, 15, -50.2): 2.4 × 1.2 × 3.4, with a 25° top carrying the Figma plate (bat glyph and coin glyph). This is ref1's steel box at the coin's foot |
| Uplight cans | Two, at u +5.6, v ±7. Ø 0.9, with a warm `#FFD2A8` lens |

All steel is SteelBeam, with SteelBrushed on the saddle flanges. Add gussets at the strut feet.

## 3.5 Ledge rock, stalagmites, deck and railings

**Rock pieces.**
- `Penny_LedgeTop_RockCave`: the lips and the top.
- `Penny_LedgePillar_RockCave`: a fluted pillar that fades into haze by Y -60.
- `Penny_LedgeWest_RockWet`: the face that takes the spray.

**Method.** Displaced cube with metaball lobes, voxel remesh at 0.5, 1.5-period strata and fractures, decimate, bake. Use chapter 01's rock helper if it has one.

**Heights.**
- Under the deck, the rock stays **below Y 14.35**.
- The north lip (z -70..-68) and west lip (x -150..-146) rise to Y 16.5–19.

**Stalagmites** (`Penny_Stalagmites_RockSpike`).
- Lathed at **24 segments**, with drip-ring bands and tips no thinner than Ø 0.3. Bases sink 0.3.
- They stand **outside the deck** and outside both camera lines to the coin. The tall spikes stand behind and to the left of the coin, framing it.
- Heights are above Y 15.

| Cluster | Spikes: (x, z) height × base Ø |
|---|---|
| S-A NW | (-147, -66) 14 × 4.2; (-143.5, -69) 6 × 2.0; (-149, -60) 4.5 × 1.6 |
| S-B W | (-148, -38) 10 × 3.4; (-148.5, -31) 5 × 1.8 |
| S-C N lip | (-120, -69.2) 7 × 2.4; (-113, -69.5) 3 × 1.3 |
| S-D S edge | (-128, -20.8) 3 × 2.0, broken stump |
| S-E SW | (-147.5, -22) 6 × 2.4 |

**Deck and edges.**
- SteelPlate 8 × 8 modules, with LED dashes on the east and south fascia (ref1).
- **Railings** on the east edge (z -57..-22, plus a -68..-67 stub) and the south edge.
- The north and west rock lips carry railings too (chapter 08).

## 3.6 CopperPenny and the warm shaft

**`CopperPenny`**: one 1024 set for both halves, generated in PIL from the heightmap and its cavity map. The obverse gets the largest UV island ([Texel allocation by visible information value](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Texel%20allocation%20by%20visible%20information%20value.md)).

| Region | Colour | Metal | Rough |
|---|---|---|---|
| Field, mid relief | `#B4643A`, low-frequency mottling | 0.95 | 0.45 |
| Worn high points (rim face, bead tops, brow, cheek, lapel, top 20% of relief) | `#E08A55` → `#E8A070` | 1.0 | 0.22–0.30 |
| Patina in recesses | dark oxide `#3A2418`, turning to muted verdigris `#55695F` in the deepest pockets | **0.0** | 0.85 |
| Edge | `#9A5634`, circumferential scratches | 0.95 | 0.40 |

- **Patina is a non-metal.** All three maps change together at its boundary ([Dust over metal without turning everything metallic](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Dust%20over%20metal%20without%20turning%20everything%20metallic.md)).
- **No painted glints** ([Keeping lighting out of the base-color map](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md)).
- **Broad wear, not glitter** ([Roughness variation at the scale of the material](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)).
- **Keep the verdigris desaturated.**

**Light hooks.** These are chapter 07's values at the blockout positions.

| Hook | Spec |
|---|---|
| S5 / L05 `ShaftPenny` (SpotLight + Beam) | From the ceiling crack (-147.4, 153.9, -62.1) down to (-135, 24, -55), `#FFD9B8`. It arrives from almost straight above and slightly behind, about 84° to the face normal. That **raking light** is what the 12° tilt is for, and it brings out the relief |
| L23 `PennyWarmFill` (PointLight) | (-121, 24, -39), `#FFB98A`, at most 0.7, Range 18, no shadows |

We add an Attachment `PennyFaceTarget` at C.

---

# Part C: Production

## 4. Headless Blender modelling

```
"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python Blender/Batcave322/Vault/scripts/build_vault.py -- --out Blender/Batcave322/Vault/out
```

**Scripts.**
- **Vault:** `vault_kit.py` (kits), `build_vault.py` (the room, plus linked-duplicate clones for previews and z-fight), `tex_vault.py`, `render_vault.py`.
- **Penny:** `coin_relief.py`, `build_penny.py`, `tex_penny.py`, `render_penny.py`.
- **Helpers:** `Blender/props_lib.py` and the read-only `b322_kit.py`.
- **Outputs:** everything goes to `<Group>/out/`.
- **Layout:** read positions from `Blockout/out/blockout_layout.json`.

**Textures.** Reuse the shared keys in `Blender/Batcave322/tex/<Key>/` and never fork them. Generate `CopperPenny` here.

**Technique.** Lathes at 48 segments (pods), 24 (stalagmites) and 128 (coin). Steel gets 0.04–0.08 bevels with 2 segments plus weighted normals; rock is remeshed, displaced and baked. Shade everything smooth with a 35° auto-smooth angle.

**Export.**
- Settings: `axis_forward='-Z'`, `axis_up='Y'`, mesh only, `path_mode='COPY'`, `embed_textures=True`, `mesh_smooth_type='FACE'`.
- The room and the penny export in world position. Each kit exports once (P1, G1, C1).
- `vault_anchors.json` holds every clone CFrame, the mannequin pivots and the light hooks ([Pivots and true dimensions through the importer](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Pivots%20and%20true%20dimensions%20through%20the%20importer.md)). `penny_anchors.json` holds C, n and `PennyFaceTarget`.

**Checks.**
- Recalculate normals outward; the glass is a true shell and the rock faces the room. Render previews with `use_backface_culling = True` ([Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Separating reversed faces from broken custom normals](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Separating%20reversed%20faces%20from%20broken%20custom%20normals.md)).
- Run `Blender/HoJ187/zfight_check.py` per FBX and on the assembled scene with clones, targeting **0 ZFIGHT / 0 NEAR**, with the 0.05 rule at every contact. Then run `Blender/Metro186/tools/fbx_truth.py`.

**Triangle budgets.** All names carry the `B322_` prefix; every object stays under 10k.

| Line | Objects (max triangles) |
|---|---|
| Props | `Vault_Pod_` SteelBeam 3,400, SteelBrushed 400, GlassPod 400, LEDCyan 500; `Vault_BoardStand` 1,250; `Vault_GadgetsG1/G2` 2,000 each; `Vault_Bench` 2,600; `Vault_Screens` 2,000; 9 ScreenGlass panes 12 each; `Vault_Case{L,M,S,Cube,Pale}` 700 each; `Vault_Locker` 1,400; `Vault_Cart` 800; `Vault_Flood` 540; `Penny_CoinObverse` 6,000; `Penny_CoinReverse` 3,000; `Penny_Cradle` 5,500; `Penny_CradlePads` 600 |
| Structures | `Vault_Floor` 2,500; `Vault_Landing` (landing, stair, fascia) 2,500; `Vault_Grates` 300; `Vault_GratePits` 300; `Vault_FrameEastSouth` 6,000; `Vault_FrameWest` 4,000; `Vault_Truss` 8,000; `Vault_Rails` 3,500; `Vault_EdgeLED` 400; `Penny_Deck` 2,500; `Penny_Rails` 3,000; `Penny_EdgeLED` 400 |
| Rock | `Vault_RockEast` 10,000; `Vault_RockSouth` 10,000; `Vault_RockBrow` 8,000; `Penny_LedgeTop` 12,000; `Penny_LedgePillar` 14,000; `Penny_LedgeWest` 6,000; `Penny_Stalagmites` 8,000 |

**Rendered totals, clones included.**
- Props ≈ 58k of the map's 120k: the vault ≈ 42k, of which the five pods take ≈ 23.5k.
- Structures ≈ 35k; rock ≈ 58k.
- The mannequins (15–25k) count under "other". Measure them in Studio, and switch to lighter accessories if they come in over 25k.

**MeshParts:** at most 44 for the vault and 14 for the penny, against the map's 260.

## 5. Materials

| Key | Used on |
|---|---|
| `SteelPlate` / `SteelBeam` / `SteelBrushed` | floor, landing, decks, bench / frames, trusses, pod body, cradle, locker / rails, back shells, rods, CasePale |
| `SteelGrate` | grates (alpha cutout, AlphaMode Transparency) |
| `RubberBlack` | cases, gadgets, pits, pads |
| `ScreenGlass` | screens, keypads, inlay, tablet. Art goes on a SurfaceGui and is never baked in |
| `LEDCyan` | **Neon**, coloured per part: `#38D2FF` accents, `#BFE6FF` interiors and light bars, `#FFF1DC` flood lenses, `#FFD2A8` penny cans. Tiny areas only |
| `CopperPenny` | the coin (see 3.6) |
| `RockCave`, `RockWet`, `RockSpike` | shared with chapter 01 and never forked |

**GlassPod transparency.**
- **Setup:** no SurfaceAppearance. `Material = Glass`, `Color = #9FC4D8`, `Transparency = 0.78`, `Reflectance = 0.05`, `CastShadow = false`.
- **Fallback:** SmoothPlastic, Transparency 0.80, Reflectance 0.10. Use whichever reads better at graphics levels 1 and 10, and record the choice.
- **Exactly two layers per pod:** the near outer wall and the far inner wall, with the opaque suit depth-tested between them. No haze cylinder, lid or sleeve: five pods in a row is the scene's worst overdraw case ([Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)).
- **Ring and lighting:** the ring sits outside the glass, and nothing depends on Future lighting ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)).

## 6. Figma assets

Load the figma-use skill first. Work in the file "Batcave 322 flat art", page **"05 Vault + Penny"**, and export PNGs to `<Group>/figma/`. If Figma is unavailable, draw in PIL **and say so in SELF_GRADE** ([Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)).

Screen art uses `#38D2FF` / `#BFE6FF` line art on navy `#0B1A2A`, with ticks only.

| Asset | Size | Content |
|---|---|---|
| `FA_Vault_W1A_SuitBlueprint`, `W1B_DataPane`, `W1C_CowlDetail` | 1024 × 640, 512 × 288, 512 × 176 | suit front and back with grid; bars, waveform and dot glyph rows (**not letters**); cowl profile |
| `FA_Vault_W2A_BatarangExploded`, `W2B_GliderSchematic`, `BenchDisplay` | 512 × 340 (×2), 1024 × 380 | batarang; glider wing; gauntlet and grapnel |
| `FA_Vault_TabletL/R` | 512 × 394 | sketches and scribbles, **illegible by design** |
| `FA_Vault_Keypad` | 256 × 320 | 3 × 4 **blank** keys and a bat-glyph status bar |
| `FA_Vault_ShadowG1U/G1L/G2U/G2L` | 512 × 256, transparent | pale `#C9D3DD` outlines at 35% |
| `FA_Vault_PortalGlyph` | 512 × 256 | bat glyph and chevrons |
| `FA_Vault_HazardStrip` | 512 × 64, tileable | amber `#C98B2B` and near-black bands |
| `FA_Penny_ObverseHeight`, `ReverseHeight` | 2048² grayscale | bust; wheat ears; groove rings |
| `FA_Penny_LecternPlate` | 512 × 256 | engraved bat and coin glyphs |

**Moderation gate.** Run it before export and again before import, because an import uploads its textures even when it fails.
- Zoom every PNG to 200%.
- Confirm there is no legible text, number, domain, handle or brand.
- On the coin art, also confirm there is no government mark and no traced portrait.
- Record the pass in `SELF_GRADE.md`.

## 7. Collision

Write `vault_collision.json` and `penny_collision.json` as boxes `{name, centre, size, ry, pitch}`. Visual meshes are CanCollide false. Rail walls rise **to the walking surface + 4.5**, in the plane of the visible rail, never in open air (chapter 08 5.1). Deliberate deviations from the art are noted below ([Collision proxies that respect visible openings](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md)).

**Vault**

| Name | Centre → size | Note |
|---|---|---|
| `VaultFloor` | (116.25, -2, 87.5) → (65.5, 2, 59) | |
| `VaultLanding` | (87.75, 1, 67) → (16.5, 4, 18) | overlaps the bridge by 0.5 |
| `VaultStairRamp` | along the nosing line (x 84..96; z 77.6, Y 3 → z 84.0, Y -1): 12 wide, 1 thick, pitch 32° | the ramp box only, no tread boxes (master) |
| `VaultWallW`, `VaultPortalHeader` | west frame, up to Y 30; header Y 15..30 | **deviation:** the open bracing is solid, so there is no exit to the void |
| `VaultWallE` / `VaultWallS` | (149.5, 14.5, 87.5) → (1, 31, 59) / (116.25, 14.5, 117.5) → (65.5, 31, 1) | |
| Rail walls | z 58 (floor Y -1..3.5; landing Y 3..7.5); landing edges x 96 and the west stub (Y 3..7.5); stair handrails x 84 and x 96, following the slope | |
| `VaultPod_P1..P5` | pod centre, Y -1..12.4 → Cylinder (13.4, 8.6, 8.6), rotated 90° about Z | radius + 0.1 (chapter 08) |
| `VaultBoard_G1/G2` · `VaultBench` | stand → (6.2, 10.1, 2.6) · (114, 0.4, 75) → (14, 2.85, 4.4), ry 30 | the bench top is walkable |
| Stacks, locker, cart, keypad posts, W2 post | one bounding box each | no visible pass-through |

Grates, screens and trusses get no collision.

**Penny**

| Name | Centre → size |
|---|---|
| `PennyDeck` | (-120.25, 14, -45) → (51.5, 2, 46). Overlaps the bridge by 0.5 |
| `PennyLipN` / `PennyLipW` | (-122.5, 16.25, -69) → (55, 6.5, 2) / (-148, 16.25, -45) → (4, 6.5, 50); tops at Y 19.5 |
| `PennyRailE` / `PennyRailS` | (-95.2, 17.25, -39.5) → (0.4, 4.5, 35) / (-120.5, 17.25, -21.8) → (51, 4.5, 0.4) |
| `PennyStand` | (-133.9, 16.5, -54.0) → (13, 3, 7), ry -132.8 |
| `PennyStrutA` / `PennyStrutB` | (-141.0, 25.3, -55.1) / (-135.6, 25.3, -61.0) → (0.9, 20.8, 0.9), ry -132.8, pitch 8° back |
| `PennyLectern` | (-129.9, 16.7, -50.2) → (2.4, 3.4, 1.2), ry -132.8 |
| Stalagmites | one box per base, to floor + 8 (chapter 08) |

**`PennyCoin`.** A Part with `Shape = Cylinder` and `Size = (2.4, 24, 24)`, at `CFrame.lookAt(C, C + n) * CFrame.Angles(0, math.rad(90), 0)`, with n = (0.718, 0.208, 0.665). Chapter 08 lists "a rotated penny box"; use this cylinder instead, because a box's corners would reach r 17. Flag the change to the lead.

## 8. Previews

**Render setup.** Eevee (Blender 4.4), world `#0E1018`, volume scatter at density 0.004 in `#2A2F4A`, lamps matching the hooks, backface culling on, R6 proxies in the pods.

**Cameras.** Place each camera at Blender (x, -z, y), track it to an empty at the look-at point, and use no roll with a vertical sensor fit.

All frames are 1920 × 1080 at a 70° vertical FOV unless noted.

| File | Camera → look-at, purpose |
|---|---|
| `pv_vault_ref2.png` | **(90, 8.5, 60)** → **(120, 1, 112)**. Rendered at 1920 × 908 with a 61° vertical FOV: Studio's FOV-70 horizontal coverage at ref2's aspect |
| `pv_vault_studio.png` | the same camera at Studio framing |
| `pv_vault_fromdeck.png` | (40, 8.5, 70) → (110, 12, 80): the clean silhouette |
| `pv_penny_ref1.png` | **(-65, 8.5, 20)** → **(-54, 24, -110)**: the full ref1 composition, with the coin at the far left (about 7% across, 37% down) |
| `pv_penny_arrival.png` | (-100, 20.5, -62) → C: the 3/4 arrival reveal |
| `pv_penny_face.png` | (-117, 20.5, -44) → C: the near face-on relief check |
| `pv_spawn_leftedge.png` | from the spawn balcony, (0, 16.5, 72) → (0, 1, -140) (master 15.4): the warm coin near the left edge |
| `pv_coin_silhouette.png` | the face camera, flat dark material on a bright backdrop: the facet check |

**Comparisons.** Build `out/compare_ref2.png` and `out/compare_ref1_full.png` in PIL, with reference and preview side by side at equal height. Grade every element as present, placed and proportioned. Also compare against the lead's blockout comparisons.

## 9. Acceptance checklist

Tick an item only with evidence: a path, a render or a measured number.

**Reference match**
- [ ] `compare_ref2.png`: every ref2 element present, in order, within ±8° of its frame-map θ. Known exceptions: P2, P4 and W2.
- [ ] The camera looks down from the landing; the foreground rails read as in 2.2; no rail crosses the hero suit.
- [ ] The pods show ref2's anatomy: dark cap, cyan ring, lit interior, stepped base with pucks, and keypad.
- [ ] `compare_ref1_full.png`: an oblique copper disc at the far left on its own platform, a steel box at its foot, waterfalls behind, and the only warm colour in frame.
- [ ] `RECEIPTS.md` covers every object group.

**Shape**
- [ ] The coin silhouette is facet-free at 200%.
- [ ] Pods read round, and stalagmites have no needle tips.
- [ ] The relief reads as a bust.
- [ ] All steel is bevelled.

**Pipeline**
- [ ] Section 4 is followed: names, material split, budgets, manifest, `truth.json` and export settings.
- [ ] Positions match `blockout_layout.json`, except the refinements in 2.3.
- [ ] Each kit is exported once and its anchors are complete.
- [ ] **0 ZFIGHT / 0 NEAR**, per FBX and on the assembled scene.
- [ ] Backface-culled renders show no holes.

**Materials and Figma**
- [ ] Shared keys are not forked.
- [ ] CopperPenny: patina metalness 0, no painted glints.
- [ ] GlassPod: two layers, with the material choice recorded.
- [ ] Figma art is exported, or the PIL fallback is declared.
- [ ] **A moderation pass is recorded.**

**Collision and gameplay**
- [ ] The JSONs load. The joints overlap by 0.5, and the stair ramp is 35° or less.
- [ ] Walk test (the lead runs Play):
  - every pod front, the bench and the coin's foot can be reached;
  - nothing can be walked through visibly;
  - the west frame is sealed, and the coin can't be climbed.
- [ ] The stair foot and the penny arrival zone are empty, and every aisle is at least 8 wide.
- [ ] `pv_vault_fromdeck.png` reads calm.
- [ ] The mannequins are anchored, scriptless and non-querying, and a grep shows no scan treats them as fighters.

**Lighting**
- [ ] The vault uses L20–L22b at this chapter's positions; the penny uses S5/L05 and L23. Only L20 and S5 cast shadows, as chapter 07 decides.
- [ ] The coin never clips to white, and the vault never outshines the computer wall.

**Interfaces and self-grade**
- [ ] Chapters 01, 02, 06, 07 and 08 have confirmed the interfaces in 2.1 and 3.1.
- [ ] `SELF_GRADE.md` names the gaps: the two extra pods, the refined pod positions, the missing near-right cases, and Figma versus the PIL fallback.
