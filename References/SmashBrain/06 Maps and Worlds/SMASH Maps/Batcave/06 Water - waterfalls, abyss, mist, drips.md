---
title: "06 Water - waterfalls, abyss, mist, drips"
tags: [maps, batcave, training-grounds, brief, water, vfx, beams, particles, audio, blender, figma]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# Batcave 322, chapter 06: Water - waterfalls, abyss, mist, drips

Related: [00 Batcave 322 - master brief](00%20Batcave%20322%20-%20master%20brief.md) · [01 Cavern shell, rock and stalactites](01%20Cavern%20shell,%20rock%20and%20stalactites.md) · [07 Lighting, atmosphere, colour script and audio](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [08 Gameplay, tutorial, collision, performance and acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md)

Builders: the **Water/VFX builder** (meshes, textures, Figma board) and the **integrator** (Studio assembly, client module). Read the master first; it wins over this chapter, and the owner's newest words win over both. Chapter 07 owns every Light, the audio mix and the client runtime, and chapter 08 owns collision, tiers and acceptance. Where they have set a value, this chapter repeats it. Coordinates are **local** to `workspace.TrainingGrounds` (world X = local X + 6000): X east, Y up, **-Z north**. Deck top is Y 3.

## 0. Scope

| Owned here | Taken from other chapters |
|---|---|
| The four waterfalls: rock lip, crest and shelf meshes; Beam curtains; emitters | Lights L24-L26 for the cold glow, with anchor positions supplied here (07 §5.1) |
| The abyss plane, its ripple Textures, reflection streaks, glints and fog bank | Loops A02-A06 and the drip plink O1, mixed and played by 07 (07 §10) |
| Drip particles (fall, crown, ring) and the `Drip()` call | Drip tips `DripTip01..10` (chapter 01) and drip timing (07 §9.3) |
| Material keys `RockWet` (master) and `WaterAbyss` (new) | Zone state, tier selection and the one Heartbeat: `BatcaveClient322` (07; 08 §8.3) |
| The ModuleScript `BatcaveWater322` | GroundGuard and the clean zone (08) |

**The sentence every layer serves** ([VFX deep dive, information before ornament](../../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md#a-deeper-way-to-design-an-effect-information-before-ornament)): *"Cold water pours out of cracks high in the west wall, falls a very long way, and dissolves into glowing mist above a black abyss whose surface you only see where light touches it."* A layer that does not support that sentence is cut.

**Owner rules that bind.** Effects are non-mesh (O-01 in the [VFX and animation compliance checklist](../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md)): all moving water is Beams and ParticleEmitters, and only rock and still water surfaces are meshes. No blinding white, nothing that blocks the screen ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)). No water effect enters the clean fight zone or the deck camera envelope (08 §1.2).

## 1. References and receipts

| Reference | Region | What we take | What we do not copy |
|---|---|---|---|
| `bc_ref1_platforms_penny_waterfalls.webp` | left third, top to middle | Two tall, narrow, streaky curtains plus fainter veils falling from high cracks. Pale blue-grey; brightest at the crest and down the centre lines; edges dissolve into vertical haze; the lower half fades into mist and darkness behind the platforms. The falls sit behind the penny. | The ink outlines, the watermark |
| `bc_ref3_tunnel_driveway.webp` | left, about 18-24 % across the frame | One fall left of the tunnel: a darker upper curtain and a **bright churning white base** at roughly platform height, with spray wider than the fall and a cold glow | The logo and title text |
| `bc_ref4_computer_platforms.png` | whole frame | Water never competes with the computer glow: the falls are the second light | |
| [Roblox "Create waterfalls with VFX"](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/tutorials/use-case-tutorials/vfx/create-waterfalls.md) | technique | The breakdown into cascade, splash, white water, foam and mist; layered Beams at different rates read as volume and dispersal | Its asset IDs and daylight values |

Before modelling, write the receipt lines into `Blender/Batcave322/out/RECEIPTS.md`: `ref1 left third: W1-W3 curtains, crest brightness, mist fade`; `ref3 left: W4 curtain and bright shelf churn`; `ref4: water below computer brightness`. The review mode is "stills inspected", not footage (PROCESS-02).

## 2. Layout: the four falls

The crest coordinates are the master's. The crest point is the **centre of the lip edge**, where the water leaves the rock. `n` is the horizontal direction the curtain faces (towards the deck's west centre for W1-W3, towards the east sight line for W4); `t = (-n.z, 0, n.x)` is the wall tangent. Chapter 01 cuts each wall notch so the rock behind the curtain is perpendicular to `n`.

| Id | Name | Crest C | Facing n | Tangent t | Water width | Lip opening | Falls to | Throw | Curtain base B |
|---|---|---|---|---|---|---|---|---|---|
| W1 | Grand | (-175, 120, -120) | (0.719, 0, 0.695) | (-0.695, 0, 0.719) | 28 | 34 | abyss, Y -84 | 12 | (-166.4, -84, -111.7) |
| W2 | High | (-150, 128, -160) | (0.565, 0, 0.825) | (-0.825, 0, 0.565) | 20 | 26 | abyss, Y -84 | 10 | (-144.4, -84, -151.8) |
| W3 | Ribbon | (-190, 110, -60) | (0.884, 0, 0.468) | (-0.468, 0, 0.884) | 14 | 18 | abyss, Y -84 | 8 | (-182.9, -84, -56.3) |
| W4 | Tunnel | (160, 95, -95) | (-0.762, 0, 0.648) | (-0.648, 0, -0.762) | 12 | 16 | shelf pool Y 2.0, then the abyss | 6 | (155.4, 2.4, -91.1) |

**Why W4 lands on a shelf.** In ref3 the base churns white at platform height. The line from the east eye (65, 8.5, 0) to W4 leaves the turntable rim (centre (115, 3, -35), r 26) 65 % of the way along, so the impact must be at Y 2.4 or higher to show above the rim. W4 therefore hits a rock shelf (pool Y 2.0), churns up to about Y 10, and spills from the shelf's notch into the abyss. The shelf is 20+ studs from any walkway.

| Sight line (07 §8) | Water in frame | Bearing from frame centre | Distance | Visible part |
|---|---|---|---|---|
| A. Spawn (0, 8.5, 70) → (0, 26, -140) | W2 and W1 in the left third; W4 near the right edge. W3 is just outside the frame (56° left; the half-angle is 51°). | W2 33° L, W1 43° L, W4 44° R | 279, 258, 230 | W1 from the crest to about Y 23 (the penny ledge hides the rest) |
| C. West edge (-65, 8.5, 20) → (-140, 30, -90) | W3, W1 and W2 behind the penny (the penny is 7° L) | W3 23° L, W1 4° L, W2 9° R | 148, 178, 199 | W1 from Y 120 to about Y 38 |
| B. East edge (65, 8.5, 0) → (150, 25, -35) | W4 in the left half, the tunnel ring just right of centre | W4 23° L, tunnel 7° R | 134 to the crest | Crest (33° up) down to the churn above the turntable rim |
| D. Vault (90, 8.5, 60) → (130, 7, 105) | none | | | |

From every walkable position the view stays within 45° of `n` (worst: W1 from the gantry top, 42°), so a non-facing sheet always shows at least 70 % of its width.

## 3. Rock lip, crest and shelf meshes (Blender)

Work only in `Blender/Batcave322/Water/`, with the headless script `water_meshes.py` (master hard rule 1). Export `out/B322_Water.fbx` in local-map position with the master's settings, then run `fbx_truth.py` (`out/truth.json`) and `zfight_check.py` (`out/zfight.json`, 0 ZFIGHT, 0 NEAR), and write `out/collision.json` and `out/manifest.json`.

| Object | Tris (max) | Description |
|---|---|---|
| `B322_Water_W1Lip_RockWet` | 3,500 | Overhanging spill slab: 40 along `t` (34 opening plus 3-stud cheeks), projecting 7 from the wall, 5 thick at the edge and 9 at the wall. The edge is a concave arc (sagitta 2.5) so the curtain gathers slightly. The underside is undercut 3 deep and 6 tall: a dark air pocket behind the water that sells depth. Top at Y 120.0. |
| `B322_Water_W1Crest_RockWet` | 3,000 | The spillway behind the lip: a trough 16 deep into the wall, narrowing from 40 to 34 wide, floor dropping 2.5 towards the lip, side walls 6-10 tall. At the back, the source crack: a dark slot 14 × 10 that runs 12 deeper and is closed at the end. |
| `W2Lip` / `W2Crest` | 3,000 / 2,500 | W1 scaled to a 26 opening |
| `W3Lip` / `W3Crest` | 2,200 / 1,800 | 18 opening; sharper and more broken (a young crack) |
| `W4Lip` / `W4Crest` | 2,200 / 1,800 | 16 opening, under chapter 01's east-wall overhang |
| `B322_Water_W4Shelf_RockWet` | 4,000 | Slab 26 (along `t`) × 18 (along `n`), rock top Y 2.0, centred on (155.4, *, -91.1). A basin 10 × 8 with its floor at Y 1.2, a rim at Y 2.6, and a 10-wide spill notch at `C + 15n` (notch floor Y 1.6). Underneath, a rock knuckle merges into the east wall 9 studs below. |
| `B322_Water_W4Pool_WaterAbyss` | 40 | Basin water: a 16-sided slab about 10 × 8, top Y 2.0, bottom Y 1.7, edges sunk 0.3 into the basin walls |
| `B322_Water_AbyssPlane_WaterAbyss` | 1,100 | A slab 0.6 thick with its top at Y -85.0. The outline follows the abyss walls and runs at least 6 studs into the shell. Grid 24 × 20. It is a slab, not a sheet, so the importer gets a real bounding box and the Texture's Top face works. |

Water-group total: about 31,000 triangles and 11 MeshParts.

**Technique** (bmesh, headless):
1. Loft the lip profile along the edge arc (rounded nose r 0.6, top falling 0.4 to the edge, undercut groove). Close the back; normals point **outward** (objects, not the inward shell).
2. Displace with two noise octaves (4-stud at 0.6, 1-stud at 0.2), cut to 15 % inside the wetted band (water width + 1 each side). Water polishes rock: a smooth channel between fractured cheeks is what makes the lip read at 200 studs.
3. Bevel the nose (0.6, 3 segments) and weight normals as a separate choice ([Bevel width and weighted normals as separate choices](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)); smooth by angle at 40°; decimate while protecting the silhouette ([Distance simplification that protects the silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Distance%20simplification%20that%20protects%20the%20silhouette.md)).
4. UVs: box projection at 32 studs per tile, V along world Y on walls (runnels run downhill) and along the flow in the channel.
5. Joins: sink 0.5-1.5 into the shell, meeting in the concave crease upstream of the lip ([Modular joins without shading or texture discontinuities](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)); pair each lip with chapter 01's wall chunk in `zfight_check.py`. Preview with backface culling from below each lip and from the four sight lines.

## 4. Materials: RockWet and WaterAbyss

Both use the procedural PIL approach of `Blender/HoJ187/pbr_gen.py`, with lighting kept out of the base colour ([Keeping lighting out of the base-color map](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md)).

**RockWet** (1024²): darker and glossier than RockCave, and **no green**.
- *Colour:* `#101318` (RockCave `#16191F` darkened) with strata ±4 % in value; vertical runnels 3-9 px wide and 8 % darker, following a downward flow noise; sparse calcite traces `#5A6270` (4 % coverage).
- *Roughness:* 0.32 base, 0.12-0.18 in the runnels, 0.45 on the tops of strata ledges (they drain), with patches at two scales ([Roughness variation at the scale of the material](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)). The master's "wet highlight `#7C8796`" is specular from the mist lights on this roughness, not paint.
- *Normal:* RockCave strata plus runnel grooves, strength 0.6. *Metalness:* 0.

**Where RockWet goes:** every lip, crest and shelf mesh. On chapter 01's shell: a band behind each curtain (curtain base width + 8 each side: W1 56, W2 46, W3 38, W4 33) from the crest down to the abyss (W4: down to the shelf), plus a 14-stud halo around the shelf. Chapter 01 splits shell chunks by material **along cracks and strata ledges**, with the boundary wandering ±4 studs, so there is never a straight seam between dry and wet rock.

**WaterAbyss** (new key, 512²; the lead appends it to master §6): colour `#07090E` (±3 % large-scale variation); normal of gentle tileable swells, three octaves, strength 0.25; roughness 0.06-0.12; metalness 0. Under Future lighting, nearby lights draw specular highlights on it. That is our "reflection", and it is what chapter 07 needs for S6's glint.

## 5. The curtain: layered Beams

| Layer | Job | FaceCamera | Texture |
|---|---|---|---|
| **CrestRoll** | Glassy water rolling over the lip, slow, catching light | false | T4 |
| **Body** | The sheet: width, mass, ragged edges | false (a stable sheet parallel to the rock) | T1 |
| **Core** | Fast, bright streak lanes down the centre | true (never collapses edge-on) | T2 |
| **Veil** | A wide, soft spray halo on and around the rock | true | T3 |

### 5.1 Attachment frame contract

Read [Beam paths need attachment axes and texture units](../../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) first. The control points lie along each attachment's **X axis**: `+CurveSize0·X` at Attachment0 and `-CurveSize1·X` at Attachment1.
- **X axis** = the flow direction at that end. At the crest: `X0 = 0.906·n + (0, -0.423, 0)` (outward and 25° down). At the base: `X1 = (0, -1, 0)`. The water leaves the lip with a throw and arrives travelling straight down.
- **Z axis** = `t` at both ends, so the frame is fixed (`Y = Z × X`) and the sheet stays parallel to the rock.
- **Verify before texturing.** Use the default texture first; if a non-FaceCamera sheet looks edge-on from view A, rotate both its attachments 90° about X. Then flow-test with an arrow texture: positive TextureSpeed must flow from the crest (Attachment0) down.
- Attachments sit on one invisible rig part per fall (`W1_Rig`: Anchored, Transparency 1, CanCollide/CanQuery/CanTouch/CastShadow false) and are placed by WorldCFrame.

**Acceleration for free (to verify).** With CurveSize1 large and CurveSize0 small, W1's first beam quarter spans about 26 studs of height and the lower quarters about 60 each. If the texture is distributed per segment rather than by arc length, it is drawn slow at the crest and fast lower down, as water accelerates. If not, the slow CrestRoll carries that cue alone.

### 5.2 W1 values (the template)

| Attachment | Position | X axis |
|---|---|---|
| `A_Roll0` (on the channel, 4 upstream) | (-177.9, 120.4, -122.8) | n |
| `A_Roll1` (22 below the lip) | (-172.1, 98.0, -117.2) | (0.244, -0.941, 0.236) |
| `A_Body0` (Body, Core, Veil) | (-174.6, 119.4, -119.6) | (0.652, -0.423, 0.630) |
| `A_Body1` (Body, Core) | (-166.4, -84.0, -111.7) | (0, -1, 0) |
| `A_Veil1` (3 further out, for parallax) | (-164.2, -84.0, -109.6) | (0, -1, 0) |

All use TextureMode Wrap. TextureSpeed is in texture cycles per second, so the apparent speed is TextureSpeed × TextureLength studs per second. The ratios between the layers (1 : 3.7 : 6.2 : 2.4) are deliberately not simple multiples, so the layers never lock into step.

| Property | CrestRoll | Body | Core | Veil |
|---|---|---|---|---|
| Width0 → Width1 | 28 → 29 | 28 → 40 | 17 → 22 | 36 → 58 |
| CurveSize0 / 1 | 4 / 10 | 18 / 70 | 16 / 60 | 22 / 80 |
| TextureLength / Speed | 10 / 0.80 (8 st/s) | 48 / 0.62 (30 st/s) | 32 / 1.55 (50 st/s) | 80 / 0.24 (19 st/s) |
| Segments | 12 | 40 | 40 | 24 |
| Transparency (time, value) | (0, 1) (0.18, 0.35) (0.7, 0.30) (1, 1) | (0, 1) (0.03, 0.30) (0.15, 0.22) (0.55, 0.30) (0.68, 0.55) (0.78, 0.88) (1, 1) | (0, 1) (0.05, 0.35) (0.2, 0.15) (0.5, 0.25) (0.66, 0.60) (0.76, 0.92) (1, 1) | (0, 1) (0.1, 0.88) (0.45, 0.78) (0.7, 0.60) (0.82, 0.72) (1, 0.92) |
| Color (time, hex) | (0, `#7C8796`) (0.35, `#C9D8FF`) (1, `#AFC2DA`) | (0, `#C9D8FF`) (0.2, `#AFC2DA`) (0.6, `#93A8C2`) (0.75, `#7FA8D9`) (1, `#7FA8D9`) | (0, `#DCE6FF`) (0.3, `#C9D8FF`) (0.7, `#A9BEDA`) (1, `#7FA8D9`) | (0, `#8FA3BF`) (0.6, `#8FA3BF`) (1, `#7FA8D9`) |
| LightEmission / LightInfluence / Brightness | 0.25 / 0.55 / 1.0 | 0.35 / 0.35 / 1.0 | 0.75 / 0.15 / 1.3 | 0.90 / 0.20 / 0.8 |
| ZOffset | +0.4 | 0 | +0.8 | -1.5 |

On the W1 Body curve, beam time 0.55 ≈ Y +29, 0.68 ≈ Y -5 and 0.78 ≈ Y -31. The curtain therefore dissolves through chapter 07's **mist band (Y -25 to -10)**, where the Veil is densest and hands over to the mist plume. Core and Veil curve slightly differently; slide their keypoints in Studio so their dissolve sits in the same band. `#7FA8D9` is chapter 07's fall-mist light colour (L24-L26), so this chapter adds no new colour. Segment counts exceed the "keypoints − 1" minimum by a wide margin.

### 5.3 W2, W3 and W4

Axes follow the contract. The `A_Roll1` X axis is `normalize(0.34·n + (0, -0.94, 0))`.

| Value | W2 High | W3 Ribbon | W4 Tunnel |
|---|---|---|---|
| `A_Roll0` | (-152.3, 128.4, -163.3) | (-193.5, 110.4, -61.9) | (163.0, 95.4, -97.6) |
| `A_Roll1`, X | (-147.7, 106.0, -156.7), (0.192, -0.940, 0.281) | (-186.5, 88.0, -58.1), (0.301, -0.940, 0.159) | (157.0, 77.0, -92.4), (-0.259, -0.940, 0.220) |
| `A_Body0`, X | (-149.7, 127.4, -159.5), (0.512, -0.423, 0.747) | (-189.5, 109.4, -59.7), (0.801, -0.423, 0.424) | (159.5, 94.4, -94.6), (-0.690, -0.423, 0.587) |
| `A_Body1` / `A_Veil1` | (-144.4, -84, -151.8) / (-142.7, -84, -149.3) | (-182.9, -84, -56.3) / no Veil | (155.4, 2.4, -91.1) / (153.1, 2.4, -89.2) |
| Widths: Roll, Body, Core, Veil | 20→21, 20→30, 12→16, 26→42 | 14→15, 14→22, 8→10, none | 12→13, 12→17, 7→9, 18→28 |
| Curves: Body, Core, Veil | 16/70, 14/62, 20/80 | 14/66, 12/58 | 10/34, 9/30, 12/40 |
| TextureLength / Speed: Roll, Body, Core, Veil | 10/0.75, 48/0.58, 32/1.45, 80/0.22 | 8/1.0, 40/0.80, 28/1.90 | 8/0.9, 40/0.75, 28/1.70, 64/0.28 |

W2 is higher and farther, so it is a touch slower; W3 is thin, young and fast. Transparency and Color reuse W1's, with keypoint times rescaled so every abyss fall dissolves in the mist band. W4's curtain is only 92 studs and stays solid into the churn, as in ref3: Body transparency (0, 1) (0.03, 0.30) (0.15, 0.22) (0.85, 0.28) (1, 0.55).

**W4 LowerSpill** (FaceCamera false, T1): from `A_Spill0` (148.6, 1.6, -85.3) to `A_Spill1` (145.5, -84, -82.7), with the contract axes. Width 9 → 15, curves 8/40, TextureLength 40, speed 1.1, Transparency (0, 1) (0.05, 0.35) (0.4, 0.45) (0.7, 0.8) (1, 1), Body colours. The shelf pool's flow comes from its ripple Texture (§9), not from another beam.

**Beam count:** W1 4, W2 4, W3 3, W4 5, reflections 2 (§9) = **18**. From view A, 15 of them are in the frustum (W3 is out of frame); together with chapter 07's 14 shaft beams that makes 29, within 08's limit of 30 visible from C1.

## 6. Strip and particle textures (PIL and Figma)

Tileable strips are mathematical, so a seeded PIL script makes them: `Blender/Batcave322/Water/tex/water_tex.py`. Particle sprites are drawn in Figma (figma-use skill first; [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)). Every PNG goes onto the Figma page **"B322 Water"** as the review board. If Figma is unavailable, PIL draws everything and the receipt says so.

**Orientation.** A beam texture's horizontal axis runs along the beam (Attachment0 → Attachment1) and its vertical axis across the width, so strips are authored **horizontally**, crest at the left edge. If the arrow test (§5.1) disagrees, rotate the PNG, not the beam.

**Alpha contract** ([Texture alpha is a production contract not a glow fix](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md)): RGB is pure white everywhere, including transparent pixels, and every shape lives in straight alpha. This rules out colour fringes by construction; all colour comes from the beam or emitter. No text, numbers or logos (VFX-16).

### 6.1 Beam strips

| File | Size (U × V) | Recipe | Mean alpha |
|---|---|---|---|
| T1 `b322_fall_body.png` | 1024 × 256 | **Lanes:** 84 streak lanes at random V (18-238), widths 2-14 px (log-uniform), strength 0.45-1.0. Each lane is a periodic noise along U (period 1024; four sines with integer frequencies 1-12) thresholded into segments 120-900 px long; the profile across V is a Gaussian with σ = width/2. **Blur:** a 24 px wrap-around box blur along U (np.roll), which keeps the tile seamless. **Foam bands:** 3 at U ≈ 140, 470 and 780 (±40), 30-60 px long, where the lanes merge with a cellular noise (threshold 0.55) and alpha rises by 0.2; they read as pulses travelling down. **Base film:** alpha 0.12 across V 24-232, so the sheet never fully opens. **Edges:** smoothstep over 20 px from a boundary that wanders ±10 px (periodic noise, frequencies 3-9), so the ragged edges move as it scrolls. | 0.45 ± 0.05, max 0.95 |
| T2 `b322_fall_core.png` | 512 × 128 | 20 lanes, 1-5 px wide, strength 0.7-1.0, segments 60-380 px; 16 px blur; 2 foam knots (U ≈ 100 and 330); 16 px edge fade; no base film | 0.28 |
| T3 `b322_fall_veil.png` | 512 × 256 | Periodic fBm (4 octaves), blurred 80 px along U and 6 px across, gamma 1.6; 64 px fade on both edges | 0.22, max 0.6 |
| T4 `b322_crest_roll.png` | 256 × 256 | Smooth base 0.55; 30 faint long streaks (+0.15, 2-6 px, 40 px blur); 4 transverse wavelet stripes (64 px period, 8 px soft, +0.2, modulated along V) that read as ripples rolling over the lip; 20 px edge fade | 0.6 |
| T5 `b322_ripple.png` | 512 × 512, tiles both ways | Sum of 6 periodic plane waves (integer wave vectors, 3-9 cycles per tile, random directions and phases); alpha = clamp(1 − abs(sum)/0.08)², which draws thin caustic-like lines 1-3 px wide; plus faint periodic Worley edges | 0.07, lines up to 0.8 |
| T6 `b322_refl_streak.png` | 256 × 64 | 9 rows of periodic dashes (12-48 px long, gaps 6-30), alpha 0.5-0.9, 2 px Gaussian across, 12 px edge fade | 0.18 |

The script keeps a runnable self-check: tile each strip 3× and assert that the mean difference across the wrap seam is under 2 levels (T5 in both axes), that mean alpha is within ±0.05 of target, and that every pixel is RGB white.

### 6.2 Particle sprites

| File | Size | Design |
|---|---|---|
| P1 `b322_spray_fb.png` | 512², 2×2 flipbook (256 cells, 12 px padding) | A spray clump: f0 a compact knot (40 % of the cell), f1 opening asymmetrically (60 %), f2 three or four lobes with gaps (75 %), f3 dissolving wisps (85 %, alpha ≤ 0.35). A stable centre pivot. |
| P2 `b322_streak.png` | 128² | A vertical streak, symmetric end to end so the VelocityParallel sign never matters: 118 × 10 px, tapering to 2 px, alpha 0.95 at the centre fading to 0 at both ends |
| P3 `b322_droplet.png` | 64² | A soft drop 22 px across, 3 px feather, a 4 px brighter spot up and left |
| P4 `b322_mist_fb.png` | 512², 2×2 (16 px padding) | A mist puff: f0 a soft mass (50 %), f1 broader with holes (70 %), f2 wispy with gaps (80 %), f3 breaking up (85 %, alpha ≤ 0.3). Feather ≥ 24 px and no alpha step over 0.08 per pixel. Frame 0 alone must still be a good puff: it is the fallback when the client drops flipbooks under memory pressure. |
| P6 `b322_glint.png` | 64² | An anamorphic soft cross: a 56 × 3 px horizontal arm, a 20 px vertical arm, a 6 px centre |
| P8 `b322_ring.png` | 128² | A ring of radius 52, 3 px wide, alpha 0.8, broken by 5 gaps of 10-25° |

That is 12 images, about 1.4 M px in total. The fog reuses P4 and the splash crown reuses P3. **Review board** ([Flipbook lifetime and texture sampling](../../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md)): each image at 1:1, tiled 3×, on `#000000`, `#16191F`, `#808080` and `#FFFFFF`, and at display size (strips at 1/8 scale, about W1 as seen from spawn). Reject any rectangle edge, seam or pivot drift. Upload through the Asset Manager and record `{name, file, px, assetId, alphaChecked, moderation}` in `Blender/Batcave322/Water/out/water_assets.json`. A file on disk is not a working effect; mark an asset as loaded only after it has been seen rendering.

## 7. ParticleEmitters

Common settings: `LockedToPart = false` (world space), `VelocityInheritance = 0`, `WindAffectsDrag = false` (global wind never bends a waterfall), `Shape = Box`, `ShapeStyle = Volume`. Each emitter has an invisible carrier Part (Anchored, Transparency 1, CanCollide/CanQuery/CanTouch/CastShadow false; Box emission needs a BasePart). On each carrier, `RightVector` = `t` and `LookVector` = `n`, so `Front` means "out from the wall". Every emitter stores its High rate in a `BaseRate` attribute, and the module writes `Rate` from it (§13). Values are for W1; the others are in §7.8.

**7.1 CrestSpray** (white water at the lip). Carrier 30 × 2 × 4 at `C + 2n + (0, -2, 0)`. P1, Grid2x2, OneShot. Rate 14; Lifetime 1.6-2.4; Speed 6-11, Front; SpreadAngle (35, 20); Acceleration (0, -22, 0); Drag 0.8. Size (time, value, envelope) (0, 3.5, 1.0) (0.4, 7, 1.5) (1, 10, 2). Transparency (0, 1) (0.12, 0.62) (0.5, 0.72) (1, 1). Color `#C9D8FF` → `#93A8C2`. Rotation 0-360, RotSpeed ±30. LightEmission 0.5, LightInfluence 0.35, Brightness 1.2, ZOffset +1.0, FacingCamera.

**7.2 FallStreaks** (fast detached streaks). Carrier 26 × 90 × 3 at `C + 10n`, Y 45 (spanning Y 0-90). Births are spread over the whole height for an even density; overshoot below Y -85 is hidden by the opaque abyss plane. P2, **VelocityParallel**. Rate 22; Lifetime 2.0-2.8; Speed 35-55, Bottom; SpreadAngle (3, 3); Acceleration (0, -30, 0); Drag 0. Size (0, 4.0, 0.8) (1, 5.0, 1.0), about 18 px long from spawn. Transparency (0, 1) (0.1, 0.35) (0.7, 0.45) (1, 1). Color `#DCE6FF` → `#7FA8D9`. LightEmission 0.85, LightInfluence 0.1, Brightness 1.2, ZOffset +1.2.

**7.3 Droplets** (W1 only). Carrier 40 × 60 × 8 at `C + 11n`, Y 60. P3, FacingCamera. Rate 16; Lifetime 1.2-2.0; Speed 3-7, Front; SpreadAngle (60, 30); Acceleration (0, -45, 0); Drag 0.2. Size (0, 0.9, 0.3) (1, 0.6). Transparency (0, 1) (0.08, 0.25) (0.8, 0.4) (1, 1). Color `#C9D8FF`. LightEmission 0.6, LightInfluence 0.4, ZOffset +1.4. A drop is about 10 px from the penny ledge and a 3 px sparkle from spawn: pure decoration.

**7.4 MistPlume** (where the water disappears). Carrier 34 × 15 × 14 at `C + 13n`, Y -17.5 (spanning Y -25 to -10, chapter 07's mist band). P4, Grid2x2, OneShot. Rate 3.5; Lifetime 7-10; Speed 2-5, Top; SpreadAngle (25, 25); Acceleration (0, 1.2, 0); Drag 0.35. Acceleration ÷ Drag gives about 3.4 st/s of buoyant drift, so the plume climbs about 30 studs and its top edge reaches about Y +28: it glows up past the deck edges and under the platforms (07 view C). Size (0, 14, 3) (0.4, 24, 5) (1, 34, 6). Transparency (0, 1) (0.15, 0.80) (0.6, 0.84) (1, 1). Color (0, `#AFC2DA`) (0.5, `#7FA8D9`) (1, `#3A4258`). Rotation 0-360, RotSpeed ±8. LightEmission 0.15, **LightInfluence 0.6** (07 requires at least 0.6 so L24-L26 light the mist from inside). ZOffset -2.

**7.5 DriftMist** (W3 only, the veil that crosses the penny ledge: "their mist drifts across the far platforms"). Carrier 14 × 20 × 20 at (-175, 60, -52), LookVector (0.99, 0, 0.13). P4, OneShot. Rate 0.8; Lifetime 14-20; Speed 2.5-4.0, Front; SpreadAngle (15, 10); Acceleration (0, 0.15, 0); Drag 0.05. Size (0, 18, 4) (1, 36, 6). Transparency (0, 1) (0.2, 0.92) (0.7, 0.93) (1, 1); at most about 2 puffs overlap, so the penny dims by under 15 %. Color `#8FA3BF` → `#6B7A92`. LightEmission 0.1 and **LightInfluence 0.8**, so a puff passing through S5's warm penny shaft warms up by itself. ZOffset -1. The puffs drift about 54 studs and fade out above the penny's face.

**7.6 ShelfSplash and ShelfMist** (W4, ref3's bright base).
- **ShelfSplash:** carrier 10 × 1 × 6 at (155.4, 2.6, -91.1). P1, OneShot. Rate 26; Lifetime 0.45-0.7; Speed 14-24, Top; SpreadAngle (45, 45); Acceleration (0, -40, 0); Drag 0.6. Size (0, 2.2, 0.6) (1, 6.5, 1.4). Transparency (0, 1) (0.12, 0.25) (0.55, 0.45) (1, 1). Color `#DCE6FF` → `#AFC2DA`. Rotation ±45, RotSpeed ±40. LightEmission 0.55, LightInfluence 0.3, ZOffset +1.5. The churn rises to about Y 10, clear of the turntable rim. This one emitter merges the tutorial's dense splash and white water.
- **ShelfMist:** carrier 16 × 4 × 10 at (154.0, 5, -89.5). P4, OneShot. Rate 4; Lifetime 4-6; Speed 4-8, Top; SpreadAngle (30, 30); Acceleration (0, 0.8, 0); Drag 0.5. Size (0, 8, 2) (0.5, 16, 3) (1, 22, 4). Transparency (0, 1) (0.12, 0.75) (0.6, 0.82) (1, 1). Color (0, `#DCE6FF`) (0.4, `#AFC2DA`) (1, `#3A4258`). LightEmission 0.2, LightInfluence 0.6, ZOffset -1. From view B it spans 17-29° left of centre, about 130 studs away; the Batmobile is 60 studs away, so the mist only ever sits behind the car and never drifts between the camera and the car or the tunnel mouth.

**7.7 FogBank and Glints** (the abyss).
- **FogBank:** two carriers over the visible abyss and none under the deck, where fog would be hidden and wasted. `Fog_W` is 120 × 12 × 210 at (-130, -66, -65), Rate 0.45; `Fog_N` is 250 × 12 × 155 at (55, -66, -97.5), Rate 0.55. Both use P4, OneShot (its four frames evolve over about 22 s). Lifetime 18-26; Speed 0.5-1.5, Top; SpreadAngle (180, 180); Drag 0.2. Size (0, 60, 10) (1, 90, 15). Transparency (0, 1) (0.25, 0.90) (0.75, 0.90) (1, 1). Color `#2A2F4A` → `#343A58`: the haze colour, a little lighter so the fog reads as a layer above black water. LightEmission 0, LightInfluence 0.5, ZOffset -4. It sits 60+ studs below every walkable surface, so the camera never enters it.
- **Glints:** carrier 40 × 0.2 × 40 at (-71.5, -84.4, -82.6), which is S6's pool (07 §4.1). P6. Rate 8; Lifetime 0.4-0.9; Speed 0. Size (0, 0) (0.3, 1.6, 0.4) (1, 0). Transparency 0.25. Color `#C9D8FF`. LightEmission 1 and **LightInfluence 0.85**: an additive particle with that much light influence shows only where light reaches it, so the glints twinkle inside the pool and vanish on dark water (verify in Studio). Under **ReducedFlashes**, the size peak drops to 1.0 and Lifetime becomes 0.8-1.2, a slower and softer twinkle.

### 7.8 Per-fall summary and totals

| Emitter | W1 | W2 | W3 | W4 |
|---|---|---|---|---|
| CrestSpray | 30 wide, Rate 14 | 22 wide, Rate 10, Size ×0.85 | none (far and thin) | 14 wide, Rate 10, Size ×0.75, Lifetime ×0.9 |
| FallStreaks | 26 × 90, Rate 22 | 18 × 90 (Y 10-100), Rate 16 | 12 × 85 (Y 0-85), Rate 10, Speed 40-60 | slab 10 × 6 at Y 82-88, Rate 12, Speed 26-34, Lifetime 1.45-1.6 (they end at the pool, never below the shelf) |
| Other | Droplets, MistPlume (Rate 3.5) | MistPlume (Rate 3, 26 wide) | MistPlume (Rate 2.5, 18 wide), DriftMist | ShelfSplash, ShelfMist |

Emitters: W1 4, W2 3, W3 3, W4 4, fog 2, glints 1, drips 3 (§10) = **20**. Steady-state live particles (Rate × mean Lifetime): W1 137, W2 84, W3 59, W4 71, abyss 27, drips at most 7: **about 385 at High**. None is inside the deck camera envelope, which 08 caps at 300.

## 8. The cold glow at the base

Chapter 07's light table already holds the three fall-mist lights; this chapter adds **no Light objects**. 07 §5.1 lets the owning chapter's anchor replace a nominal position, so the water rig supplies these anchors:

| 07 id | Serves | Anchor (replaces nominal) | Colour / Brightness / Range (07) | Note |
|---|---|---|---|---|
| L24 FallMistNW | W1 + W2 | `W12_GlowAnchor` (-154.2, -18, -130.2), between the two plumes, 22 studs from each | `#7FA8D9` / 1.4 / 50 | lights both plumes and the RockWet bands |
| L25 FallMistW | W3 | `W3_GlowAnchor` (-181.2, -18, -55.3) | `#7FA8D9` / 1.2 / 45 | |
| L26 FallMistE | W4 | `W4_GlowAnchor` (154.7, 8, -90.5), above the shelf pool | `#7FA8D9` / 1.1 / **request Range 30** | 07's nominal (158, -12, -95) would sit under the shelf. At Range 30 it stops 42 studs short of the turntable, leaving the Batmobile's "museum light" alone. It is MedHigh, so it is off on Low; the churn still reads through its own LightEmission. |

Each light sits inside its mist, so one light does three jobs: it lights the mist from within, puts a specular sheen on the RockWet band, and gives the plume a cold core. Lighting the abyss surface is S6's job (L06).

## 9. The abyss water plane

**Surface.** `AbyssPlane` at Y -85 (CanCollide, CanQuery, CanTouch and CastShadow false; 08 §5.2) with a WaterAbyss SurfaceAppearance: black in the dark, a dark mirror sheen wherever light reaches it. **Terrain water was rejected:** its settings are place-wide and would change every map, and Roblox has no screen-space reflections anyway.

**Ripples.** Two Textures with T5 on the Top face. Textures are lit like the surface, so the lines show only inside lit pools (S6's) and vanish in the dark, which is exactly the look we want.

| Texture | StudsPerTileU / V | Color3 | Transparency | Scroll U / V (studs/s) |
|---|---|---|---|---|
| `RippleA` | 48 / 48 | `#8FA6C8` | 0.55 | +1.6 / +0.9 |
| `RippleB` | 31 / 37 (non-square, to break repetition) | `#8FA6C8` | 0.65 | -1.1 / +1.3 |
| `W4Pool.Ripple` | 8 / 8 | `#AFC2DA` | 0.45 | about -2.3 / +1.9, from the impact towards the notch (flip the signs if it runs backwards) |

`BatcaveWater322.Step(dt)` is called from chapter 07's single Heartbeat while the player is inside. On Low it does nothing (the ripple is static, 08 §8.3). Offsets are wrapped so floats never drift:

```lua
function Water.Step(dt)
	if not active or tier == "Low" then
		return
	end
	for _, r in ripples do
		local tex = r.tex
		tex.OffsetStudsU = (tex.OffsetStudsU + r.du * dt) % tex.StudsPerTileU
		tex.OffsetStudsV = (tex.OffsetStudsV + r.dv * dt) % tex.StudsPerTileV
	end
end
```

**Reflections.** Roblox has no true reflections, so the abyss reflects in two honest ways: specular sheen from real lights, and two flat **reflection streaks**. A reflection lies between the viewer and the source, and the deck is compact compared with the distances, so each streak runs from the source's foot towards the deck centre (0, -84.7, 35). The streaks are flat Beams 0.3 above the plane (X axes along the streak direction d, Z axes (−d.z, 0, d.x)), FaceCamera false, T6, TextureLength 18, TextureSpeed 0.05 (a slow shimmer), LightEmission 1, LightInfluence 0, Segments 8, Transparency (0, 0.55) (0.3, 0.7) (1, 1):
- `RefW1`: (-166.4, -84.7, -111.7) → (-113.9, -84.7, -65.4), width 14 → 18, `#7FA8D9`, Brightness 0.6.
- `RefPenny`: (-122, -84.7, -45) → (-80.2, -84.7, -17.6), width 8 → 10, `#E08A55`, Brightness 0.35. A faint copper echo under the hero object, seen from the West Wing Bridge, and the only warm colour in the abyss.

Streaks for W2, W3 and the screens were rejected: from every sight line they fall under the causeway or behind the penny ledge, and 08's view-A beam cap has no room for them.

**Depth fog** comes from three layers: chapter 07's Atmosphere (per pixel, never sorting), the FogBank 20 studs above the water hiding the plane's far edges, and the curtains dissolving long before the bottom ([Atmospheric depth without erasing navigation cues](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Atmospheric%20depth%20without%20erasing%20navigation%20cues.md)). If Atmosphere (Density 0.44) hides W2 from view A, raise W2's Core Brightness (up to 1.6) and record it; never ask for thinner haze.

## 10. Drips from stalactite tips

Tips `DripTip01..10` come from chapter 01, none over the fight core (07 §9.3), and every landing is in the perimeter band or off the deck (08 §1.2). Chapter 07 owns the timing (a drip every 3-7 s from a tip within 80 studs, plink O1 at `t = √(2h ÷ 196.2)`); this chapter owns the particles, on the same clock.

**One shared set of emitters, not one per tip** (ten per-tip emitters would cost 10 of the map's 40). 07's scheduler calls `BatcaveWater322.Drip(tipName)`, which:
1. uses the landing point cached at `Init` (one downward raycast per tip against the TrainingGrounds collision folder; a tip with no hit is dropped, so nothing ever spawns at a guessed point, VFX-26);
2. moves `A_Tip` to the tip, sets `DripFall.Lifetime = NumberRange.new(t)`, and calls `Emit(1)`, so the drop dies exactly when it lands;
3. after `t` (checking a generation token), moves `A_Land` 0.08 above the landing point and emits the crown and the ring;
4. returns `landingPoint, t, surfaceName`, so 07 plays O1 at the same point on the same frame.

On `Exit()` the token is bumped, and all three emitters are disabled and `Clear()`ed (CLEANUP-03). Drips are off on Low (08 §8.3).

| Emitter | Settings |
|---|---|
| `DripFall` (on `A_Tip`) | P2, VelocityParallel, Rate 0, Speed 0, **Acceleration (0, -196.2, 0)** (07's sync requirement), Drag 0. Size (0, 0.4) (1, 2.6): speed grows with age, so length grows with it as honest motion blur (about 3.5 studs per frame at landing). Transparency (0, 0.2) (1, 0.35), Color `#C9D8FF`, LightEmission 0.6, LightInfluence 0.5. |
| `DripCrown` (on `A_Land`) | P3, Rate 0, Emit(5): Lifetime 0.28-0.42, Speed 5-9, Top, SpreadAngle (55, 55), Acceleration (0, -55, 0), Drag 1, Size (0, 0.18) (1, 0.08), Transparency (0, 0.2) (0.7, 0.4) (1, 1), LightEmission 0.5, LightInfluence 0.6 |
| `DripRing` (on `A_Land`) | P8, VelocityPerpendicular, Top, Speed 0.01 (so it lies flat), Rate 0, Emit(1): Lifetime 0.5, Size (0, 0.3) (1, 1.8), Transparency (0, 0.35) (1, 1), LightEmission 0.3, LightInfluence 0.8 |

A drip is pale and tiny and has its own sound, so it never reads as a hit effect, as [Weather layers that respect the arena](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Design%20Recipes/06%20Weather%20layers%20that%20respect%20the%20arena.md) asks of ambient layers.

## 11. Sound design

Chapter 07 owns the mix, the groups (`Batcave322_Amb`, `Batcave322_Sfx`), the loop lifecycle and the reverb. This chapter supplies the carriers and the asset brief. Each roar carrier is an Attachment on the fall's rig.

| 07 id | Source | Carrier position | Volume | RollOff (InverseTapered) min / max | Asset |
|---|---|---|---|---|---|
| A03 | W1 roar | (-172, 20, -118) | 0.90 | 35 / 300 | LoopLarge |
| A04 | W2 roar | (-148, 20, -156) | 0.80 | 35 / 300 | LoopLarge at PlaybackSpeed 0.93 (no phasing with A03) |
| A05 | W3 roar | (-186, 15, -60) | 0.85 | 35 / 300 | LoopSmall |
| A06 | W4 roar | (158, 15, -95) | 0.70 | 25 / 220 | LoopSmall (the shelf churn) |
| A02 | Abyss wash, **the echo layer** | (0, -60, -30) | 0.40 | 90 / 420 | LoopBed |
| O1 | Drip plink, 3 variants | the point returned by `Drip()` | 0.28 | 6 / 60 | short and pitched, 0.90-1.15 |

**Distance falloff.** Each roar has an EqualizerSoundEffect (HighGain -6, LowGain +1): Roblox has no air absorption, so darkening fakes distance (07). The roars grow smoothly as you walk west; the closest ear is the penny ledge, 66 studs from W3 and 88 from W1.

**The echo layer** is A02, the late diffuse return of all the falls from the whole cavern. With the cave reverb (07 §10.4: `AmbientReverb = Cave`, or the fallback `ReverbSoundEffect` on both groups, DecayTime 3.2, WetLevel -8) it gives the roars their size. A discrete EchoSoundEffect on the roars was rejected: inaudible on broadband noise, and it would double the reverb. The drips carry the audible echo through the reverb tail.

**Transitions and lifecycle** follow 07 §10.5 ([Loop lifecycle and cancellation](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md), [Environmental transitions without mix jumps](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Environmental%20transitions%20without%20mix%20jumps.md)): random `TimePosition`, 2.5 s in, 1.2 s out, generation tokens, no sub-zones. **Masking:** at spawn a punch sits 10-12 dB above the ambience ([Combat cue priority and masking](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Combat%20cue%20priority%20and%20masking.md)); the water never rumbles the camera (08 §9).

**Asset brief for 07's manifest** (permission-safe only; [Audio permissions and fallback assets](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Audio%20permissions%20and%20fallback%20assets.md)):
- **LoopLarge:** a seamless loop of 30 s or more; broadband roar with its energy at 80 Hz-2 kHz; no tonal parts, birds, wind or voices.
- **LoopSmall:** 20 s or more; splashier, with more energy at 1-6 kHz.
- **LoopBed:** 40 s or more; a distant cavern rumble, low-passed below 1.5 kHz.
- **O1:** dry plinks of 40-120 ms with a short pitched ring.

## 12. Runtime: `BatcaveWater322`

A ModuleScript at `ReplicatedStorage.SpiderCombat.BatcaveWater322`, required by chapter 07's `BatcaveClient322`. It owns no connections of its own, so the cave keeps one Heartbeat and one zone owner.

| Function | Called by `BatcaveClient322` | Does |
|---|---|---|
| `Init(map)` | once, when the map is ready | resolves references (`WaitForChild` with a 10 s timeout; if missing, warn once and stay inert), caches the drip raycasts and reads the `BaseRate` attributes |
| `Enter()` / `Exit()` | on zone change | sets `active`; on exit bumps the drip token and clears the drip emitters |
| `Step(dt)` | every Heartbeat while inside | ripple offsets (§9) |
| `SetTier(tier, reducedFlashes)` | on entry and on every setting change | applies §13 |
| `Drip(tipName)` | 07's drip scheduler | §10 |

```
workspace.TrainingGrounds.Water
├ W1: W1Lip, W1Crest · W1_Rig (attachments, W12_GlowAnchor, A03 carrier) · Beams · FX (carriers + emitters)
├ W2, W3, W4 (same pattern; W4 adds W4Shelf, W4Pool, LowerSpill, W4_GlowAnchor)
├ Abyss: AbyssPlane (+ RippleA, RippleB) · RefW1, RefPenny (+ rig) · Fog_W, Fog_N · Glints · A02 carrier
└ Drips: Drips_Carrier (A_Tip: DripFall · A_Land: DripCrown, DripRing)
```

Emitters and beams are placed `Enabled = true`, so the plumes are in steady state when a player arrives, and are left running elsewhere: the map is 6000 studs from the others and nothing renders at that distance. Nothing is created at runtime.

## 13. Quality tiers

The tier comes from `BatcaveClient322` (SavedQualityLevel plus the game's Low-effects setting; 07 §11, 08 §8.3). Information goes last and decoration first ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md), CLEANUP-14). On **Low, everything is halved or more**, and every fall still shows its rock lip, a moving body and a dissolve into mist.

| Layer | High | Medium | Low |
|---|---|---|---|
| Curtain layers per fall (08: 3 / 2 / 1) | Body, Core, Veil + CrestRoll | Body, Core + CrestRoll | Body only |
| W4 LowerSpill, reflection streaks | on | on | off |
| Spray, streak and mist emitter Rates | `BaseRate` | × 0.75 | × 0.5 |
| Mist and fog Size | as specified | as specified | × 1.15 (half the count, about two thirds of the fill) |
| Glints | on | on | off |
| Drips | on | on | off |
| Abyss ripple | scrolling | scrolling | static |
| Beams / emitters / live particles | 18 / 20 / ~385 | 15 / 20 / ~290 | 4 / 16 / ~185 |

Changing `Rate` affects only new births, so a tier change thins the effect gradually and never pops. Also check the game's Low setting combined with Roblox graphics quality 1, where the engine thins particles itself: all four falls must still be recognisable.

## 14. Transparency overlap and sorting

Roblox sorts transparent objects per object (each beam, each emitter), not per pixel, so two overlapping layers at similar depths can swap order as the camera moves and the picture pops ([Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)). **Additive layers commute**: a swap between additive layers is invisible, and a swap involving a normal-blended layer changes the image by at most that layer's opacity. The water is built around that bound.

**The spawn → W1 stack, front to back:** chapter 07's shafts (S5 overlaps W1 on screen, and S6 overlaps W2's right edge) → DriftMist (alpha ≤ 0.08) → spray, streaks and droplets (additive-dominant) → Core (LightEmission 0.75) → Body (0.35) → Veil (0.9) → MistPlume (alpha ≤ 0.2) → FogBank (alpha ≤ 0.1) → abyss plane (opaque). Atmosphere is per pixel and does not sort.

1. **Depth separation from the shafts.** S5 sits about 80 studs nearer than W1 and S6 about 95 nearer than W2, so their order never swaps. Rule: no shaft Beam within 15 studs, in depth, of a curtain plane (25 preferred). A shaft that lights a crest lands on the rock beside it.
2. **Additive or faint.** A water layer that can overlap a shaft is LightEmission ≥ 0.7 or peak opacity ≤ 0.12. The Body and the plumes are the exceptions, which is why rule 1 keeps them away in depth. 07's shaft cores and halos are at most 0.34 and 0.18 opaque, which bounds any residual swap.
3. **A fixed ZOffset ladder at every fall:** Droplets +1.4, Streaks +1.2, Spray +1.0, Core +0.8, Roll +0.4, Body 0, Veil -1.5, Mist -2, Fog -4. Steps of at least 0.4 studs, the same at all four falls.
4. **No white fog** (VFX-23): overlaps never sum to an opaque white patch (acceptance W-11).
5. **Test:** a slow 30° pan at spawn, a 360° orbit on gantry level 3 (07 view F, nearest to W4), and a walk along the penny ledge rail. Record 10 s clips and step through them looking for pops.

## 15. Performance budget

| Item | Water | Map budget |
|---|---|---|
| Triangles / MeshParts | ≤ 32,000 / 11 | "other" ≤ 65k / ≤ 260 |
| Beams | 18 (15 in frustum from view A) | ≤ 60; ≤ 30 visible from C1 (with 07's 14: 29) |
| ParticleEmitters / live particles | 20 / ≤ 400 High, ≤ 200 Low | ≤ 40 / ≤ 2,500 (with 07's 7 and ~340: 27 and ~725) |
| Lights / looping sounds | 0 new (L24-L26 and A02-A06 are in 07's tables) | ≤ 28 / ≤ 14 |
| Textures | 12 VFX images (~1.4 M px) + RockWet 1024² + WaterAbyss 512² | ≤ 40 sets |
| Transparent coverage | ≤ 0.9 screen-equivalents at view A (fog 0.45, falls 0.3, mist 0.15); ≤ 1.2 at the worst walkable spots (gantry level 3 facing W4; the penny ledge rail facing W3) | |
| Script | `Step`: 3 Texture writes per frame, ≤ 0.05 ms | 07's 0.3 ms average |

Performance is claimed only from a profiled heaviest moment (CLEANUP-15; [Measure non-mesh cost without erasing the attack](../../../03%20VFX/Non-mesh%20Production/Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md)): 08's scenario S2 with water parked and unparked (08 §8.2), plus views C and F (07's heaviest overdraw), cold and warm. Target: water adds ≤ 0.6 ms at view A. Until measured, the budget is "unprofiled".

## 16. Collision

| Object | Collision |
|---|---|
| Lips, crests, beams, emitters, carriers, rigs, anchors | None: CanCollide, CanQuery and CanTouch all false (08 §6). Everything is out of reach, and CanQuery false keeps the camera and the drip raycasts off the invisible carriers. |
| `W4Shelf` | One box in `collision.json`: `{name: "W4Shelf", centre: [155.4, 0.5, -91.1], size: [26, 3, 18], ry: <yaw of t>, pitch: 0}`. Unreachable by design, but anyone knocked onto it stands on what they see. |
| `W4Pool`, `AbyssPlane` | None, and no queries. GroundGuard's catch plane is at Y -20 (08 §5.2), far above the water, so nobody ever visibly sinks through it. |

## 17. Handoffs and decisions for the lead

| To | Item |
|---|---|
| 01 | Wall notches perpendicular to `n` at each crest; RockWet bands split along cracks; the east-wall overhang over W4; `DripTip01..10`; shell chunks near each notch for the z-fight pairing |
| 07 | **Drip contract change:** a shared emitter set behind `Drip(tipName)` instead of "drip emitters named per tip" (saves 9 emitters; timing and the 196.2 gravity are unchanged). **L26** moves to `W4_GlowAnchor` with Range 30. Water uses 18 beams; with 07's 14 shaft beams, 29 are in the frustum from view A, within 08's 30. Mist LightInfluence ≥ 0.6 is met. |
| 08 | No drips in the clean zone; mist never over the deck; abyss with no collision and no queries; falls mixed under combat cues |
| Lead | Append the `WaterAbyss` material key to master §6 |

## 18. Acceptance checklist

Evidence goes to `Blender/Batcave322/Water/out/ACCEPT_06.md`, with each id marked **pass**, **fail** or **not run** and an evidence path. Use the labels "authored candidate", "visually reviewed candidate" or "integrated candidate"; never "perfect" (PROCESS-05, PROCESS-06). Captures are 1920 × 1080 at FOV 70 from 07 §8's views, taken in Play **by the lead only** (master hard rule 2; 08 C10). Luma is Rec.709 over 9 × 9 px boxes (07 §2).

**Geometry and export**
- W-01: `zfight.json` (the water FBX, and each lip/crest paired with its chapter 01 wall chunk) shows 0 ZFIGHT and 0 NEAR.
- W-02: names follow `B322_Water_<Thing>_<Material>`; each object is within its triangle budget and the group is ≤ 32k.
- W-03: backface-culled previews from below each lip and from views A-D show no holes.
- W-04: RockWet band edges follow cracks; no straight seam is visible from any view.

**View A (ref4, centre of ref1)**
- W-10: W2 and W1 in the left third, with W1's crest inside the frame. The screen wall stays at 190 luma or more and the brightest; the falls' brightest box is at least 20 luma below it.
- W-11: W1's mean curtain luma is at least 1.6 × that of the rock beside it; no overlap forms a white patch.
- W-12: two captures 0.5 s apart differ by at least 3 levels on average inside the curtain, and Core, Body and Veil read as three distinct speeds at normal playback.
- W-13: no rectangle edge, seam or tile repeat in a 4× crop of each curtain edge.

**View C (ref1, left third)**
- W-20: W3, W1 and W2 behind the penny; the falls' streak peaks are 110-160 luma; the penny is the strongest colour but not the brightest value (07 view C).
- W-21: over 30 s, the penny's luma never drops below 85 % of its maximum (the DriftMist never hides it).
- W-22: the curtains dissolve into glowing mist in the band below the platforms, with no hard bottom edge.

**View B (ref3)**
- W-30: W4 is left of the tunnel ring, and its churn shows above the turntable rim, wider than the fall and at no more than 140 luma (below the tunnel arcs at 150-190).
- W-31: no shelf mist or spray passes in front of the Batmobile or the tunnel mouth, and L26 does not relight the turntable.

**View D (ref2)**
- W-40: no water in frame or showing through walls; W4's roar is faint, and stepping in and out of the annex changes nothing in the mix.

**Abyss**
- W-50: the abyss reads 6-18 luma except in S6's pool, where ripple lines move and glints twinkle; no plane edge is visible from any walkable spot.
- W-51: RefW1 reads as faint vertical shimmer, and RefPenny is the only warm accent below.

**Drips**
- W-60: over 5 minutes idle on High, every splash appears on the frame its drop disappears (±1) with O1 in sync; no landing is in the clean zone; nothing remains after `Exit()`.

**Audio**
- W-70: walking from spawn to the penny ledge, the roars grow smoothly with no steps; at spawn the punch sits 10-12 dB above the ambience (listening notes recorded).

**Tiers, lifecycle, transparency, performance**
- W-80: Low, and Low with Roblox quality 1, captured at views A-C: every fall is still recognisable and the counts match §13.
- W-81: after 10 enter/exit cycles, emitters, connections and Workspace descendants are back to baseline (CLEANUP-10).
- W-82: the §14 clips show no sorting pops.
- W-83: the §15 MicroProfiler capture is attached; otherwise this line is "not run" and the budget stays "unprofiled".
- W-84: the owner compares the captures with the references and calls the water spot on. Until then, this chapter is a candidate.

Related vault notes: [VFX deep dive](../../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md) · [Non-mesh VFX production atlas](../../../03%20VFX/Non-mesh%20Production/INDEX.md) · [Water momentum and frost deposition](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Design%20Recipes/01%20Water%20momentum%20and%20frost%20deposition.md) · [Water explosion distinguishes surface movement from bright impact](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Visual%20Studies/04%20Water%20explosion%20distinguishes%20surface%20movement%20from%20bright%20impact.md) · [Render cost versus visual complexity](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Render%20cost%20versus%20visual%20complexity.md) · [Cold audio starts and loading priorities](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Cold%20audio%20starts%20and%20loading%20priorities.md) · [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
