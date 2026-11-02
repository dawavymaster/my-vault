---
title: "04 Vehicle bay - tunnel, driveway, turntable, Batmobile"
tags: [maps, batcave, training-grounds, brief, vehicle-bay, batmobile, tunnel, blender, figma]
date: 2026-10-21
status: production-brief
---

> [!warning] Layout revised after the blockout: see master brief section 15. Where coordinates here differ, section 15 and blockout_layout.json win.

# 04 Vehicle bay: tunnel, driveway, turntable, Batmobile

Related: [Batcave 322 master brief](00%20Batcave%20322%20-%20master%20brief.md) · [01 Shell](01%20Cavern%20shell,%20rock%20and%20stalactites.md) · [02 Structure](02%20Platforms,%20stairs,%20trusses%20and%20railings.md) · [06 Water](06%20Water%20-%20waterfalls,%20abyss,%20mist,%20drips.md) · [07 Lighting](07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) · [08 Acceptance](08%20Gameplay,%20tutorial,%20collision,%20performance%20and%20acceptance.md)

Builder: **Vehicle builder** (headless Blender only, never Studio). Integrator: the lead. All coordinates are **map-local**: X east, Y up, -Z north; add `MapOffset` (6000, 0, 0) for world. Blender (x, y, z) = (X, -Z, Y).

## 0. Intent

The owner asked for "a large driveway that leads to a platform with the batmobile." This zone is the east half of the cave and the second landmark after the computer glow:

- a **gigantic concentric tunnel ring** bored into the east wall;
- a **long panelled driveway** climbing from a turntable up into that ring;
- the **Batmobile** parked on the **turntable**, lit from above like a museum piece.

In the [landmark hierarchy](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Landmark%20hierarchy%20from%20skyline%20to%20local%20doorway.md) the ring is the east skyline, the driveway the route and the car the focal object: protect those three silhouettes above every detail. This is a free-roam reward space, not a fighting zone, and must never steal readability from the deck ([Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md)).

## 1. Read before you model

Read the master's §14 list, then these, which this chapter leans on:

- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): smooth, never faceted; no blinding white; no void.
- [Blender pipeline](../../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md), [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md), [Reference-first creation](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).
- [Hall of Justice Lobby](../Hall%20of%20Justice%20Lobby.md) (zfight and walk tooling), [Metropolis](../Metropolis.md) (Persistent + RenderFidelity Precise precedent), [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md) (BM257 is the v257 cutscene car).
- [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md) (walk 16, sprint 26, blur tier 36, flight 28 for 3.2 s) and [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md) (zip reach 50).

## 2. References and receipts

**ref3 (`bc_ref3_tunnel_driveway.webp`) is this chapter's master image.** Open it before every session.

| ref3 region | What is there | Our build |
|---|---|---|
| Centre-left circle | Colossal bore; mouth is a **stack of concentric rings** stepping back into the rock; bright **arcs of light** on the inner crown, fading with depth; misty glow inside | Collar C1-C4 (§4.1), ribs and bands (§4.2), ring lights (§4.3), depth devices (§4.4) |
| Centre | Long straight **ramp** climbing *into* the tube, riding in the **lower part of the bore**; **interlocking stepped plates**; raised kerbs; fascia panels | Driveway (§5) |
| Bottom-centre | **Batmobile** at the ramp foot; a figure beside it (car ≈ 4 figures long) | BM257 on the turntable (§7): 23.2 long = 4.6 R6 |
| Bottom | Railed walkways and a landing at the ramp foot | Walk ring, perimeter rail, run-out (§6) |
| Left | **Waterfall** past the tunnel's left edge | Waterfall #4 interface (§8) |
| Top | Heavy **stalactites** in front of the ring | Request to ch 01 (§3.5) |
| Centre-right / right | Huge rock column; platform with **floodlights on poles** | Ch 01 request; two flood poles (§5.6) |

Never copy the Telltale logo, credits or painting. Write one `Blender/Batcave322/out/RECEIPTS.md` line per object group, for example: "ref3, centre-left, mouth: 4 stepped concentric rings, segment joints, bright crown arcs → C1-C4 + G1."

## 3. Layout, rulings and coordinates

### 3.1 Fixed anchors (from the master)

| Anchor | Value |
|---|---|
| Turntable | centre (115, 3, -35), r 26, top Y 3.00 |
| Bay axis | the line z = -35, shared by turntable, driveway and tunnel |
| Driveway | 24 wide, top Y 40 |
| Tunnel | axis along X, mouth centre (190, 40, -35), bore r 34, collar outer r 46 |

### 3.2 Ruling V-1: the driveway slope (lead sign-off required)

The master's straight line "from (170, 40, -35) to (141, 3, -35)" drops 37 studs over 29 horizontal: **52°**. That fails walkability and does not match ref3, where the ramp climbs moderately, rides low in the bore and keeps rising inside the tube. `Humanoid.MaxSlopeAngle` defaults to 89°, so 52° is technically climbable. In practice R6 bodies lean badly, the camera fights the pitch, and sprinters (26-36 studs/s) leave the ground on the way down.

**Cap: no walkable driveway surface steeper than 22° (grade 40%), and no kink sharper than 11.4°.**

- Every anchor in §3.1 is kept.
- Only *where* Y 40 is reached changes: 59.5 studs **inside** the tunnel.
- The deck crosses the mouth plane at Y 17.4, 22.6 below the bore centre. That is ref3's picture: the ramp enters the lower ring and climbs up the tube.

If the lead rejects V-1, no walkable straight ramp fits between x 141 and 190 (the best possible is 37° with no landings). Escalate to the owner rather than build 52°. The lead should update the master's "Driveway ramp" row and §4.2 to match.

### 3.3 Ruling V-2: tunnel z

The master's ASCII plan labels the ring "(190, 40, -40)" while its table says -35. Use **z -35** so turntable, driveway and tunnel are coaxial (within the master's ±10 tolerance).

### 3.4 Plan and elevation

**Turntable polar convention:** x = 115 + r·cos θ, z = -35 + r·sin θ, with θ measured from east (+X) towards south (+Z). So θ 0° = driveway, 150° = west-south-west landing, 270° = north.

| Segment | x from → to | Deck top Y | Grade / angle | Surface length |
|---|---|---|---|---|
| Run-out | arc r 26 (138.2 at the kerbs) → 151 | 3.00 | flat | 10-12.8 |
| Ease 1 (concave) | 151 → 157 | 3.00 → 4.20 | 20% / 11.31° | 6.12 |
| Ramp | 157 → 243.5 | 4.20 → 38.80 | 40% / 21.80° | 93.16 |
| Ease 2 (convex) | 243.5 → 249.5 | 38.80 → 40.00 | 20% / 11.31° | 6.12 |
| Top deck | 249.5 → 268 (gate) | 40.00 | flat | 18.5 |
| Visual deck only | 268 → 300 | 40.00 | flat | not walkable |

Check heights:

| x | 166 | 182 | 186 | **190 (mouth)** | 194 | 202 | 226 |
|---|---|---|---|---|---|---|---|
| Deck top Y | 7.8 | 14.2 | 15.8 | **17.4** | 19.0 | 22.2 | 31.8 |

- Turntable rim to gate ≈ 134 studs, about 8.4 s at walk speed.
- At the mouth the bore is 50.8 wide at deck level: 13.4 studs open each side of the deck, with the invert (Y 6) 9 studs below the deck girders.

### 3.5 Interfaces

| With | Contract |
|---|---|
| Ch 01 shell | (a) East-wall opening, clear radius ≥ 47, round (≈196, 40, -35). Our rock skirt (§4.5) tucks ≥ 1 behind the shell surface. (b) Stalactite cluster in front of the ring's upper-left: roots over x 170-185, z -60..-25; tips at Y 64-78; one dominant + 3 satellites. (c) Rock column right of the tunnel in P1, about (172, *, 12), 18-26 wide, Y -90 to the ceiling, never covering the driveway between x 141 and 190. (d) Ceiling Y at the four halo-rod roots (§6.5). |
| Ch 02 structure | **W bridge:** deck edge (70, 3, -8) to rim θ 150° (92.5, 3, -22), 12 wide, heading 32° north of east. **N bridge:** rim θ 270° (115, 3, -61) to the gantry base (z -90), 10 wide. A level-3 balcony on the gantry's south face at x 115. Railing kit (3.5 tall) in sloped and arc variants. |
| Ch 06 water | Waterfall #4 crest (160, 95, -95); its plunge and spray stay ≥ 25 studs from our north rail (z -46.7). We provide wet UVs on the collar's north quadrant. |
| Ch 07 lighting and audio | Our 4 lights, 9 Beams, 2 emitters and 2 loops (§9) count against the map budget. |
| Ch 08 integration | Collision JSON with a `Cylinder` extension. Edge policy: outside rails 3.5 tall and jumpable; inside-tunnel rails 7.5. GroundGuard handles falls. Acceptance route V (§14). |

## 4. The tunnel

### 4.1 Collar: concentric ring segments

The mouth is a **lens barrel**: four rings, each set 1.2 deeper into the tunnel. Every step shows a lit front annulus and a shadowed inner cylinder. That is ref3's stacked look.

| Ring | Radii | Front face x | Depth | Segments | Detail |
|---|---|---|---|---|---|
| C1 | 40-46 | 186.0 | 4 | 24 × 15° | Steel bands at r 41 and 45 (0.8 wide, 0.12 proud), 48 bolts on the outer band, crown emblem plaque |
| C2 | 37-40 | 187.2 | 4 | 20 × 18° | Band at r 38.5 |
| C3 | 35-37 | 188.4 | 4 | 16 × 22.5° | Heavier chamfer |
| C4 lip | 34-35 | 189.6 | 4 | continuous | The bore lining starts 0.1 inside it, at x 193.5 |

- **Segments** are separate revolved solids with 0.2 gaps. A continuous backing ring sits 0.3 deeper, so the joints read as dark grooves, never void. The differing counts stagger the joints like brick courses.
- **Chamfers:** concrete 0.35 (1 segment); steel 0.08 (2 segments).
- **Silhouette:** 96 radial divisions on C1-C3 (0.025 chord sag at r 46). The ring must never look polygonal ([Smooth shading cannot repair a faceted silhouette](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md)).
- **Crown plaque:** the Figma bat emblem (§11.4), extruded 0.4, SteelBrushed, 7.5 × 3.0, centred at (188, 83, -35) between the bands.
- The collar's bottom dips to Y -6 and fades into the abyss. Do not cut it.

### 4.2 Bore, ribs, steel bands

- **Bore lining:**
  - r 34 from x 193.5 to x 262, then tapering to r 31 at x 340 (r = 34 - 3·(x-262)/78).
  - 64 divisions; end cap at x 340.
  - **Normals point inward**, like the cave shell (master rule 4).
- **Ribs:**
  - Concrete rings 1.4 proud of the lining, 2.4 wide along X, 0.3 chamfers.
  - Outer radius r(x) + 0.05, so they penetrate the lining.
  - x **202, 214, 226, 238, 250, 262**, then **273, 283, 292, 300, 307, 313, 318, 322** (spacing compressing from 11 to 4).
- **Steel bands:**
  - Two per rib on its inner edges (0.3 × 0.12, penetrating 0.05).
  - 12 bolted brackets per rib carry the bridge bents (§5.5).
- **Lining panels:**
  - Formwork joints every 6 studs along X and every 11.25° round, from the texture.
  - UV seam at φ 180°, hidden under the deck.

### 4.3 Interior ring lights

Each lit rib has a Neon arc band (0.5 wide × 0.25) in a groove on its inner face, sitting 0.05 below the groove lips. The arc spans φ -100° to +100° from the crown; the deck hides the bottom. Three MeshParts let the value step with depth:

| Group | Ribs (x) | Neon Color |
|---|---|---|
| G1 near (ref3's bright crown arcs) | 202, 214, 226 | `#8FB4CF` |
| G2 mid | 238, 250, 262 | `#6A879E` |
| G3 far | 273, 283, 292, 300, 307, 313 | `#465A6C` |

Nothing above `#BFE6FF` (owner: no blinding white; master Bloom threshold ≥ 1.2). Ribs 318 and 322 stay dark, silhouetted only by the far glow.

### 4.4 Depth illusion (all five required)

1. **Compressed rib spacing** beyond the gate, where nobody can walk close enough to see the trick.
2. **Radius taper** 34 → 31. Subtle: no view may read a cone.
3. **Value falloff:** the ring lights step G1 → G3, and there is no light object beyond x 287, so the concrete sinks to ambient. Never paint darkness into the colour map ([Keeping lighting out of the base-color map](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Keeping%20lighting%20out%20of%20the%20base-color%20map.md)).
4. **Fog cards:** three FaceCamera Beams spanning the bore at x 284, 302 and 322 (width = bore diameter).
   - Transparency 0.90 / 0.86 / 0.80.
   - Color `#2E3550` / `#36405E` / `#435072`.
   - LightEmission 0.3.
   - They hide the deck's end.
5. **Far glow:** Neon disc `#53687E`, r 31, at x 336. It reads as lit mist and backlights the last ribs as thin rims. Add the "tunnel breath" fog emitter (§9).

### 4.5 Mouth rock transition

`B322_Veh_TunnelMouthRock_RockCave` is an annular skirt from r 45.4 out to an irregular edge around r 68.

- **Base mesh:** a 96 × 12 polar grid in the plane x 188.5. Push it back to x 196-205 with increasing radius so it dishes into chapter 01's wall.
- **Displacement (three layers):**
  - chunky Voronoi, amplitude 2.5;
  - horizontal strata (fBm stretched 4:1 along Y, amplitude 1.2, matching chapter 01);
  - three cracks radiating from the collar at φ 35°, 160° and 290°.
- **Finish:** decimate to budget, then shade smooth at 40° auto-smooth.
- **Fit:**
  - The inner lip **intersects** C1's outer cylinder 0.6 deep (never coplanar), leaving 2.5 studs of C1's rim visible.
  - The outer edge tucks ≥ 1 behind the shell.
  - Normals face west.
  - The north arc uses RockWet.

### 4.6 Gate and the tunnel's end

The walkable deck ends at x 268 in a **light-curtain gate**:

- **Posts:** two square posts (1 × 1 × 10, SteelBrushed, chamfered, with an LED slit) at z -35 ± 12.4.
- **Beams:** four horizontal Beams between the posts at Y 41.0, 42.4, 43.8 and 45.2. Width 0.1, `#38D2FF`, LightEmission 1, Transparency 0.35.
- It reads as "no entry" yet keeps the tube visually open.
- **Collision:** a full bore disc (§12).
- **Beyond the gate:** the visual deck runs on to x 300 and vanishes into the fog.

## 5. The driveway

### 5.1 Walkability

The four kinks are short easing segments, so a humanoid never meets more than an 11.3° change of grade. Test speeds are walk 16, sprint 26 and blur tier 36; at 36 down 21.8° the drop is 14.4 studs/s, and the convex Ease 2 keeps sprinters from launching off the crest.

The 10-stud flat run-out at the bottom and the 18.5-stud top deck are full width: room to stop, turn and see the way back ([Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md)). The route is two-way.

### 5.2 Cross-section (24 wide)

| Band | Distance from the axis | Surface |
|---|---|---|
| Main | 0 to ±6 | interlocking stepped plates |
| Grip | ±6 to ±11 | transverse slots |
| Kerb | ±11 to ±12 | raised 0.6, top chamfer 0.15, light channel on the inner face |

- **Deck plate:** 0.4 thick.
- **Girders:** two box girders 1.2 × 2.0 at z ±7, their tops 0.05 below the plate underside, plus cross-beams every 6 studs.
- **Fascia (x 141-194):** recessed panels 5.8 × 1.4, as on ref3's ramp side.

### 5.3 Panel pattern

One repeat tile, 24 × 12 studs, is designed in Figma as `VB_DrivePanel` (1024 × 512) and converted by PIL into `SteelPlate_Drive` (§11.2).

- **Plates:** 6 × 6, each with a 1 × 1 step notch at two diagonal corners, laid in running bond (offset 3), so neighbours key together like ref3.
- **Seams:** 0.25 wide, -25% value, raised highlight bevels in the normal map, roughness 0.35 on the lips so they catch the mouth wash.
- **Grip slots:** 0.3 wide every 1.0.
- **Tyre-track polish:** two bands 2.6 wide at z ±4.55 (the BM257 rear track), roughness 0.35 against 0.62. Low-frequency, so it never sparkles while the camera moves ([Roughness variation](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)).
- **Deck A/B join (x 194):** the pattern phase is continuous across it, and the join is hidden under a 0.06-proud expansion plate ([Modular joins](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)).

### 5.4 Rails and light strips

- **Rails:** chapter 02's 3.5-tall kit, sloped variant.
  - Posts vertical, every 3 studs along the surface, standing on the kerb tops at z -46.7 and -23.3.
  - Tubes ≤ 0.5 in diameter use 12 sides (sag < 0.01 stud, sub-pixel from anywhere reachable); anything thicker uses 24+.
- **Light strips:** one continuous Neon strip per side in the kerb channel, from the run-out to the gate.
  - 0.12 × 0.08, set 0.05 back from the channel lips.
  - `#2FA9CC`: a darker cyan that guides without blooming.

### 5.5 Supports

- **Outside bents** at x **150, 166, 182**, each with:
  - two box columns 2.2 × 2.2 at z -35 ± 9, from the girders down to Y -80, where they dissolve in abyss fog;
  - a cross-head 28 long × 2.0 deep;
  - X-bracing every 16 studs (flats 0.8 × 0.4);
  - bolted gussets at every joint. Columns penetrate the cross-head 0.05.
- **Warren trusses** under both girders, x 141-194: depth 4, a diagonal every 4. These are the "trusses into the abyss" seen from the deck edge.
- **Bore bents** at every rib from 202 to 292:
  - a cross-beam under the deck spanning the chord (≈ 54.7 long at x 202, ≈ 67.8 at x 262), bolted into the rib brackets;
  - two struts from the girders down to the bore wall at ±40°.
  - Result: the deck floats in the tube, as in ref3.

### 5.6 Flood poles

Two poles frame the ramp foot like gateposts (ref3's floodlights on poles), mounted on the ends of bent 150's cross-head at (151, *, -48) and (151, *, -22).

- Pole 9 tall, Ø 0.5, 24 sides.
- Square head 1.2 × 0.8, aimed at the car, with a warm Neon lens `#E8DCC6`.
- No light object, and no collision (they stand outside the rail line).

## 6. The turntable

### 6.1 Rings

| r | Element | Top Y | Spins? |
|---|---|---|---|
| 0-13.0 | Inlay disc (glossy black steel + Figma emblem) and the emblem LED | 4.20 | **yes** (optional) |
| 13.0-13.5 | Dais rim, polished; cyan LED groove on its side at Y 3.5 | 4.30 | no |
| 13.5-13.8 | Turntable gap (dark recess) | 2.60 | no |
| 13.8-26.0 | Walk ring: 24 radial plates, polar UVs | 3.00 | no |
| 14.5 | Museum rail: 16 stanchions, 2.2 tall, LED under the top rail | 5.20 | no |
| 18.0 | Flush cyan LED ring, 0.2 wide | 2.95 | no |
| 25.0-26.0 | Rounded kerb band, 0.15 proud, broken at the landings | 3.15 | no |
| 25.6 | Perimeter rail 3.5 tall. Gaps: E θ ±26.75° (driveway), W 136.8-163.2°, N 259-281° | 6.50 | no |
| below 24.5-26 | Rim girder with 48 cyan LED dots on the fascia | 0-2.4 | no |

- Every ring except the inlay is rotation-invariant, so it stays static and **nobody ever stands on a moving floor**.
- A steel threshold arc (r 25.4-26.6, θ ±26.75°, top 3.06) covers the walk-ring / run-out joint.
- Clear walk width between the two rails is **10.8**: room for two fighters to pass and turn ([Clearance envelopes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md)). Keep the ring empty of props.

### 6.2 Dais and bat-emblem inlay

- **Inlay disc:** r 13.0, Y 4.05-4.20.
  - It floats 0.05 over the static dais body (top 4.00) and is **recessed 0.10** below the rim: an inlay, not a lid.
  - The 0.05 radial hairline to the rim is the real turntable gap, with dark body beneath, never void.
- **Emblem:** our own Figma bat (§11.4), 24 wingspan × 9, brushed steel `#8A939E` on glossy black with a 0.2 dark outline seam.
  - Head towards the car's nose, wings across the car's width.
  - The 12.1-wide car hides the body; **6 studs of each wing show on either side**. This is the reward view from the ramp and the gantry.
- **Emblem LED:** a 0.08 Neon strip following the outline, offset 0.15 (`#2FA9CC`). It is a separate MeshPart that spins with the disc.

### 6.3 Structure below

All SteelBeam:

- rim ring girder, box 1.4 × 2.4, 96 divisions;
- bearing race ring r 12.0-13.4 under the dais, 96 bolt heads;
- 8 radial I-girders from a central drum (r 5, Y -2 to 2.4);
- a column r 3.5 from the drum down to Y -60;
- 4 knee braces from the column at Y -12 to the girders at r 18.

### 6.4 Optional slow rotation (server-safe)

Default **off**: map attribute `VB_RotateDegPerSec` = 0 (try 3, one turn per 120 s). How it stays server-safe:

- **Client only.** A LocalScript moves the anchored visual parts in `TrainingGrounds.VehicleBay.Spin` (inlay, emblem LED and the 13 BM257 clones) with `workspace:BulkMoveTo`. Client CFrame writes on anchored parts never replicate, so there is no server loop, no network traffic and no physics.
- **Every client sees the same angle**, because it is derived from `workspace:GetServerTimeNow()`.
- **Collision never moves.** Every proxy in the bay is rotation-invariant (§12), so spin can never desync from physics.
- **Rotate about the axis, never part centres.** The emblem LED and car parts are asymmetric. Use the `TurntableAxis` attribute (world Vector3 = local (115, 4.20, -35) + MapOffset).
- Skip the update when the camera is more than 600 studs away.

```lua
local RunService = game:GetService("RunService")
local bay = workspace:WaitForChild("TrainingGrounds"):WaitForChild("VehicleBay")
local spin = bay:WaitForChild("Spin")
local axis = CFrame.new(bay:GetAttribute("TurntableAxis"))
local parts, rel, out = {}, {}, {}
for _, p in spin:GetDescendants() do
	if p:IsA("BasePart") then
		table.insert(parts, p)
		table.insert(rel, axis:ToObjectSpace(p.CFrame))
	end
end
RunService.RenderStepped:Connect(function()
	local speed = bay:GetAttribute("VB_RotateDegPerSec") or 0
	if speed == 0 then return end
	if (workspace.CurrentCamera.CFrame.Position - axis.Position).Magnitude > 600 then return end
	local base = axis * CFrame.Angles(0, math.rad((workspace:GetServerTimeNow() * speed) % 360), 0)
	for i, r in rel do out[i] = base * r end
	workspace:BulkMoveTo(parts, out, Enum.BulkMoveMode.FireCFrameChanged)
end)
```

The snippet has no mid-line `--` comments (master rule 10). The headlight SpotLight is parented to a car part, so it turns with the car.

### 6.5 Overhead rig: the "museum light"

**Problem:** Roblox lights reach at most **60 studs**, so a SpotLight at the ceiling (Y 120+) can never light the car. **Fix:** give the light a physical source.

- **Halo rig** (`B322_Veh_HaloRig_SteelBeam`):
  - A box-section ring 0.9 × 1.4, r 16, at Y 36, centred on the axis.
  - It hangs from **four tension rods** (Ø 0.35, 12 sides) at θ 45°, 135°, 225° and 315°, each rising into the haze and ending ≥ 1 inside the ceiling rock (about Y 125; chapter 01 confirms).
- **Six spot cans** (24 sides) under the ring every 60°, all aimed at the car, with warm lenses `#E8DCC6`.
  - The **key can is at θ 315°**, (126.3, 35, -46.3).
  - That puts it behind the car as seen from P1, so glints run along the hood spine and canopy towards the camera.
- **The visible shaft** (chapter 07): two FaceCamera Beams from the ceiling crack (117, 120, -37) down to (115, 4.5, -35). They pass **through the open halo ring**, so the steel frames the shaft and the eye reads "light from above". Dust particles fill it (§9).
- **Clearance:** the rig sits above Y 34.6 at r ≥ 15, clear of any useful camera ([Reserving camera space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reserving%20camera%20space%20inside%20detailed%20architecture.md)). The rods stay ≥ 40 studs from the gantry tower.

## 7. The Batmobile

### 7.1 Reuse BM257

- **Source:** `Blender/Batman257/env/batmobile.py` and `out/BM257_Batmobile_manifest.json`.
  - 13 objects, **9,932 tris**: 5 body roles, a deflector pair, lamps, tail and 4 wheels.
  - That is within the master's 25k vehicle budget, and it counts **separately** from this chapter's 70k.
- **Already in Studio:** the cutscene import used `Blender/Batman257/game/filer257.lua` to file it under `ReplicatedStorage.SpiderCombat.Batman257Assets.<set>`.
  - Each part already has true size, the 180° yaw fix and an `Offset` attribute (its centre in the car frame).
  - CanCollide, CanQuery and CanTouch are all false.
- **Clone, don't move.** The lead **clones** the parts (the v257 cutscene still needs the originals) into `TrainingGrounds.VehicleBay.Spin.Batmobile`, placing each at `carPivot * storedCFrame`.
- **Textures:** check every TextureID. If one is missing or black ("pending review"), upload `Blender/Batman257/out/tex/BM257_Armor.png` / `BM257_Palette.png` fresh and swap.
- **No re-export by the builder.** Only if the owner flags facets under the key light: a separate display pass `BM322_Batmobile` (armour-edge bevel 0.05, weighted normals, ≤ 25k).

### 7.2 Scale check

| Measure | BM257 | Verdict |
|---|---|---|
| Length | 23.2 | 4.6 R6 heights; ref3's car is about 4 figures ✓ |
| Width / height | 12.1 / 7.75 (canopy 6.47) | Canopy above an R6 head: monumental, matches the cathedral scale and the cutscene ✓ |
| Rear tyre | Ø 4.8 | About R6 shoulder height |
| Max swept radius about origin | 12.3 (deflector corners 12.06, fins 12.0) | Inside the inlay (13.0); 2.2 clear of the museum rail when spinning ✓ |

### 7.3 Parked pose

- **Pivot:** (115, **4.15**, -35), the ground centre between the axles. The tyres sink 0.05 into the inlay.
- **Yaw:** `CFrame.Angles(0, math.rad(-90), 0)`, i.e. **nose east, towards the driveway**. In the lore the car drove down, the turntable spun it round, and it now sits ready to launch. From P1 we see its right flank and rear three-quarter, with the tail lights and turbine glow facing the deck.
- **Front wheels:** steered 12° to the car's right, rim faces towards the deck. For each: `pivot * CFrame.new(hub) * CFrame.Angles(0, math.rad(-12), 0) * CFrame.new(-hub) * stored`.
- **Suspension:** at rest; no pitch or roll.

### 7.4 Glow and reflection highlight

| Part | Setting |
|---|---|
| `BM257_Batmobile_Lamps` | Neon `#E6DCC8` (warm, never `#FFFFFF`) |
| `BM257_Batmobile_Tail` | Neon `#6E1A12`, a dim glow |
| `BM257_Batmobile_05_Exhaust` | Neon `#7A3414`, subtle |
| Armour parts | Material Metal (specular under the key light) |
| `BM257_Batmobile_02_Glass` | Glass, Transparency 0.15, Reflectance 0.2 |

- **Headlights:** one SpotLight `VB_Headlights` on an Attachment at car-local (0, 2.2, -11.8). Two warm pools land on the run-out and the foot of the ramp, tying car and driveway together in P1.
- **Reflection highlight:** Roblox has no planar reflections, so it is authored in three parts:
  1. The key-can placement (§6.5) puts specular streaks on the hood, canopy ribs and fins.
  2. The inlay is the glossiest surface in the bay (roughness 0.15-0.2), so the key light paints a soft pedestal pool round the car.
  3. The rougher walk ring (0.6) stops that pool at the rim.
- **Rejected:** a mirrored under-floor car. It doubles the tris, needs a transparent floor under walking players, and breaks at low angles.

### 7.5 Not an obstacle; collision

- **Not in the way:** the car sits behind the museum rail, off the fighting deck. Routes between the W, N and E landings go round the walk ring (worst case about 63 studs).
- **Camera:** BM257 parts are CanCollide false and the proxies are Transparency 1. The default Poppercam only occludes on parts that are CanCollide true and under 25% transparent, so **the car never pulls the camera in**.
- **Collision:** the museum-rail ring (invisible, 7.5 tall, above R6's 6.37-stud jump at JumpPower 50) plus a **swept cylinder** r 12.5, Y 4.2-12.0. Both are rotation-invariant, so they are right with spin on or off. A flyer who lands on top stands at Y 12.0, level with the fin tips: acceptable.
- Visual meshes are CanQuery false, so zip aim assist cannot target the car, the halo rods or the bore.

## 8. Relations: waterfall and gantry tower

**Waterfall #4** (crest (160, 95, -95), chapter 06):

- **P1 placement:** it sits at bearing 45° north of east, left of the ring (15.6°), as in ref3. The sheet falls about 14 studs north of C1's edge (z -81): close, as in ref3.
- **Mist:** it drifts over the collar's north quadrant, which gets the wet UV region (§11.1) and RockWet on the skirt.
- **Spray:** none reaches the driveway (plunge ≥ 25 from the north rail).
- **Sound:** the roar is clearly audible at the turntable but sits under the tunnel drone inside the bore ([Environmental transitions without mix jumps](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Environmental%20transitions%20without%20mix%20jumps.md)).

**Gantry tower** (x 95-135, z -130..-90; levels 3/27/51; chapter 02):

- **Placement:** north of the turntable via the N bridge; just outside P1's left edge.
- **Downlights:** they must not land on the emblem. The bay's key light belongs to this chapter.
- **Balcony:** its level-3 south balcony is the emblem reward view (P6).
- **Halo rods:** they stay at z ≥ -50, far from the tower's face at z -90.

## 9. Lighting, VFX and audio hooks (requests to chapter 07)

| Name | Type | Position → aim | Settings | Shadows |
|---|---|---|---|---|
| `VB_KeyLight` | SpotLight in the key can | (126.3, 35, -46.3) → (115, 6, -35) | Angle 45, Range 42, Brightness 2.2, `#FFF1DC` | **on** |
| `VB_Headlights` | SpotLight on the car | car-local (0, 2.2, -11.8), forward | Angle 55, Range 36, Brightness 1.4, `#FFF1DC` | off |
| `VB_TunnelInner` | PointLight | (232, 52, -35) | Range 55, Brightness 1.0, `#9FC4E8` | off |
| `VB_MouthWash` | SpotLight under the crown | (192, 70, -35) → (165, 10, -35) | Angle 70, Range 58, Brightness 0.9, `#BFD4F0` | off |

That is 4 lights, 1 with shadows. It **replaces** the master's separate turntable-shaft SpotLight, which could not reach anyway.

| Hook | Spec |
|---|---|
| Shaft Beams ×2 | (117, 120, -37) → (115, 4.5, -35). FaceCamera. Widths 5→20 and 7→24. Transparency 1 → 0.90 → 0.94 along the length. LightEmission 0.6, `#C9D8FF`. Figma gradient `VB_ShaftGrad` |
| Fog Beams ×3; curtain Beams ×4 | §4.4, §4.6 |
| `VB_ShaftDust` | Cylinder r 7, Y 6-34. Rate 4, Lifetime 10, Size 0.12-0.2, LightEmission 1, `#C9D8FF`, Transparency 0.4. ≤ 40 live |
| `VB_TunnelBreath` | Box (285, 40, -35), 40 × 50 × 50. Rate 2, Lifetime 14-18, Size 18-26, Transparency 0.93→1, drift -X at 0.5-1.5, `#2A2F4A`. ≤ 36 live |
| `VB_TunnelDrone` | Loop at the mouth. RollOffMaxDistance 120, Volume 0.35 |
| `VB_TurntableHum` | Loop at the axis, existing **only while** spin > 0. RollOffMaxDistance 40, Volume 0.25. Destroy on unload ([Loop lifecycle and cancellation](../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md)) |

**Low graphics tier:** drop `VB_ShaftDust` and the nearest fog card first. Never drop the light curtain (it carries information) or the ring lights ([Graceful visual quality tiers](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Graceful%20visual%20quality%20tiers.md)).

## 10. Headless Blender modelling

### 10.1 Files

Work only in `Blender/Batcave322/Vehicle/`:

| Script | Job |
|---|---|
| `veh_lib.py` | Copies the accumulate/put/export/manifest pattern of `Blender/Batman257/env/bm257.py` (author in Roblox coordinates, convert with `B()`, split by material); uses `Blender/props_lib.py` for lathe, tube, box and bevel |
| `veh_tunnel.py`, `veh_driveway.py`, `veh_turntable.py` | One per area |
| `veh_tex.py` | PIL maps, like `Blender/HoJ187/pbr_gen.py` |
| `veh_build.py` | Runs all of the above and exports |
| `veh_preview.py` | P1-P8 |

```
"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python Blender/Batcave322/Vehicle/veh_build.py
```

Outputs in `Vehicle/out/`:

- `B322_Veh.fbx`, `B322_Veh_manifest.json`, `B322_Veh_collision.json`;
- `B322_Veh_anchors.json`: pivot, axis, lights, Beam ends, emitters, sounds, cameras;
- `truth.json` (`Blender/Metro186/tools/fbx_truth.py`) and `zfight_report.json` (`Blender/HoJ187/zfight_check.py`);
- `previews/`.

FBX export: world (local-map) position, `axis_forward='-Z'`, `axis_up='Y'`, embedded textures, `mesh_smooth_type='FACE'`.

### 10.2 Objects and triangle budget (≤ 70,000; plan 64,400)

| `B322_Veh_…` | Tris | `B322_Veh_…` | Tris |
|---|---|---|---|
| `TunnelCollar_ConcreteTunnel` | 6,000 | `DrivewayDeckA_SteelPlate` (x 138-194) | 2,800 |
| `TunnelCollarBands_SteelBeam` | 2,000 | `DrivewayDeckB_SteelPlate` (194-300) | 2,800 |
| `TunnelCrownEmblem_SteelBrushed` | 600 | `DrivewayKerbs_SteelBeam` | 2,800 |
| `TunnelBoreA_ConcreteTunnel` | 3,600 | `DrivewayRails_SteelBrushed` (+ gate posts) | 3,000 |
| `TunnelBoreB_ConcreteTunnel` | 3,200 | `DrivewayStrips_LEDCyan` | 600 |
| `TunnelRibs_ConcreteTunnel` | 4,800 | `DrivewaySupports_SteelBeam` | 5,000 |
| `TunnelRibBands_SteelBeam` | 2,800 | `DrivewayFloods_SteelBrushed` | 700 |
| `TunnelRingLights1/2/3_LEDCyan` | 3 × 800 | `TurntableRing_SteelPlate` | 2,600 |
| `TunnelFarGlow_LEDCyan` | 200 | `TurntableStructure_SteelBeam` | 3,400 |
| `TunnelMouthRock_RockCave` | 4,800 | `TurntableDais_SteelPlate` | 1,400 |
| `HaloRig_SteelBeam` | 2,100 | `TurntableInlay_SteelBrushed` (spins) | 500 |
| `VehLampLenses_LEDCyan` (warm Color) | 300 | `TurntableEmblemLED_LEDCyan` (spins) | 300 |
| `TurntableRail_SteelBrushed` | 3,000 | `TurntableLEDs_LEDCyan` | 1,000 |

- 28 MeshParts, each under 10k, plus 13 BM257 clones.
- `LEDCyan` is the Neon key; the ring lights, lenses and glow override its Color as listed.
- 5,600 tris are held in reserve for review fixes.

### 10.3 Technique

- **Rings** (collar segments, ribs, bands, lights, race, rim girder): revolve closed profiles about the tunnel axis (Blender X through (190, 35, 40)) or the turntable axis. Revolve partial arcs for segments. No open sheets.
- **Deck:** sweep the cross-section along the §3.4 polyline with mitred kinks. Do not round them: the visual must match the piecewise collision within ±0.05.
- **Rails:** instance posts and rails along the same polyline.
- **Emblem:**
  - Enable `io_curve_svg` (`bpy.ops.preferences.addon_enable(module='io_curve_svg')`) and import `figma/VB_BatEmblem.svg`. If that fails, have the Figma builder export a flattened point list (≤ 0.05 error).
  - Scale to a 24 wingspan; extrude 0.4 for the plaque; offset 0.15 and sweep 0.08² for the LED.
  - The inlay is a 128-division disc.
- **Bevels:** steel 0.08-0.12 (2 segments) plus Weighted Normal; concrete 0.25-0.4 (1 segment); auto-smooth 35° ([Bevel width and weighted normals](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)).
- **Normals:** outward on solids. The **bore and end cap face inward**; the **rock skirt faces west**. Check with the Face Orientation overlay *and* backface-culled renders from inside the tunnel; treat reversed faces and broken custom normals as separate defects ([Separating reversed faces](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Separating%20reversed%20faces%20from%20broken%20custom%20normals.md)).
- **UVs:**
  - Cylindrical for rings and the bore, seams at φ 180° under the deck.
  - **Polar on the walk ring** (U = θ with 10 repeats, V = r), so plate seams run radially instead of crossing the radial grooves.
  - Box-projected for steel, 8 px padding.

### 10.4 Z-fight offsets (target ZFIGHT 0 / NEAR 0)

| Contact | Rule |
|---|---|
| Collar segments / backing ring | backing 0.3 deeper, 0.2 gaps |
| Rock skirt / C1 | intersects 0.6 |
| Lining / C4 | starts 0.1 inside C4 |
| Ribs / lining | penetrate 0.05 |
| Bands / ribs | penetrate 0.05 |
| Ring lights | 0.05 below the groove lips |
| Inlay / dais body | floats 0.05 |
| Inlay / rim | 0.10 step |
| Tyres / inlay | sink 0.05 |
| LED ring / walk ring | 0.05 below the floor |
| Threshold arc | 0.06 proud |
| Deck A/B | 0.06-proud joint plate |
| Girders / deck plate | girder tops 0.05 below the plate underside, bridged by penetrating gussets |
| Strips / kerb channel | 0.05 back from the lips |

Run `zfight_check.py` on `B322_Veh.fbx` alone, then merged with chapter 01's east-wall chunk and chapter 02's W and N bridges.

## 11. Materials and textures

All maps are 1024² (colour, normal, roughness, metalness), generated by `veh_tex.py` and applied by the lead per the import notes. No lighting in base colour.

### 11.1 ConcreteTunnel (new set)

- **Tile:** 12 × 12 studs (85 px/stud).
- **Colour:** `#2B3038`, ±6% low-frequency mottling, fine aggregate speckle, vertical drip stains (-10%).
- **Normal:** 0.08-deep formwork V-joints every 6 studs, 4 tie-hole dimples per panel.
- **Roughness:** 0.82 base, 0.55 in stains, 0.9 in joints. Metal 0.
- **Wet region:** the rightmost 25% of the atlas (roughness 0.35-0.5, colour -8%). The collar's north-quadrant and lower UV islands sit there.
- **Ribs:** reuse the set, with the joint grain rotated to run along each rib.

### 11.2 SteelPlate (shared key)

- **Walk ring:** chapter 02's shared `SteelPlate` set, with polar UVs.
- **`SteelPlate_Drive`** (extra set, same key), built from the `VB_DrivePanel` mask:
  - base `#22262D`, roughness 0.62, metal 0.55;
  - tyre tracks at roughness 0.35;
  - seams -25% value with roughness 0.35 lips.
- **`SteelPlate_Inlay`** (extra set), built from the Figma emblem:
  - glossy black (roughness 0.15-0.2, metal 0.7);
  - brushed emblem (roughness 0.4, radial brushing in the normal map);
  - dark outline seam.

### 11.3 SteelBeam and reused keys

- **SteelBeam** (shared, chapter 02): gunmetal `#22262D`, wear via roughness and normal, not paint. Used on bands, supports, structure and the halo rig.
- **Reused keys:** `SteelBrushed` (rails, posts, plaque, inlay), `RockCave` / `RockWet` (skirt, chapter 01 sets) and `LEDCyan` (Neon).
- This chapter adds **3 new sets** to the master's 40.

### 11.4 Figma assets (load figma-use first)

File "Batcave 322 vehicle bay flat art", exported to `Blender/Batcave322/figma/`:

| Asset | Size | What it is |
|---|---|---|
| `VB_BatEmblem` | SVG + 1024 PNG | Our own bat symbol: pointed ears, three scallops per wing, 24 × 9. DC marks are allowed, but we draw it ourselves rather than tracing a film logo |
| `VB_DrivePanel` | 1024 × 512 | Plate-seam and track mask |
| `VB_ShaftGrad` | 64 × 512 | Shaft gradient |

**Moderation:** no text, digits, URLs or handles. Check every PNG before export, because imports upload embedded textures even when they fail.

## 12. Collision (`B322_Veh_collision.json`)

**Conventions:**

- `centre` and `size` are in local studs.
- `pitch` is the rise of the box's +X end: `CFrame.new(centre) * CFrame.Angles(0, 0, math.rad(pitch))`.
- **Extension for chapter 08:** `shape: "Cylinder"` with `height` and `diameter`, built as a Part with Shape Cylinder, Size (h, d, d), `CFrame.new(centre) * CFrame.Angles(0, 0, math.pi/2)`.
- Collision parts: Transparency 1, CanCollide and CanQuery true, CanTouch false.
- Visual meshes: CanCollide, CanQuery and CanTouch all false ([Physics collision fidelity as a contract](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Physics%20collision%20fidelity%20as%20a%20contract.md)).

| Name | Shape | Centre | Size | Pitch |
|---|---|---|---|---|
| `VB_Col_TurntableFloor` | Cylinder | (115, 2.5, -35) | h 1, d 52 | n/a |
| `VB_Col_CarSwept` | Cylinder | (115, 8.1, -35) | h 7.8, d 25.0 | n/a |
| `VB_Col_RunOut` | Block | (144, 2.5, -35) | (14, 1, 24) | 0 |
| `VB_Col_Ease1` | Block | (154.098, 3.110, -35) | (6.12, 1, 24) | 11.31 |
| `VB_Col_Ramp` | Block | (200.436, 21.036, -35) | (93.16, 1, 24) | 21.80 |
| `VB_Col_Ease2` | Block | (246.598, 38.910, -35) | (6.12, 1, 24) | 11.31 |
| `VB_Col_TopDeck` | Block | (258.75, 39.5, -35) | (18.5, 1, 24) | 0 |
| `VB_Col_Gate` | Block | (268.5, 40, -35) | (1, 70, 70), the whole bore | 0 |
| `VB_Col_Rail{N,S}_RunOut` | Block | (144.6, 4.75, -46.7 / -23.3) | (12.8, 3.5, 0.6) | 0 |
| `VB_Col_Rail{N,S}_Ease1` | Block | (153.657, 5.316, ±) | (6.12, 3.5, 0.6) | 11.31 |
| `VB_Col_Rail{N,S}_RampOut` (x 157-186) | Block | (170.850, 11.625, ±) | (31.23, 3.5, 0.6) | 21.80 |
| `VB_Col_Rail{N,S}_RampIn` (x 186-243.5) | Block | (213.357, 30.782, ±) | (61.93, **7.5**, 0.6) | 21.80 |
| `VB_Col_Rail{N,S}_Ease2` | Block | (245.765, 43.077, ±) | (6.12, 7.5, 0.6) | 11.31 |
| `VB_Col_Rail{N,S}_Top` | Block | (258.75, 43.75, ±) | (18.5, 7.5, 0.6) | 0 |

**Script-generated** (formulas, not hand lists):

- **Pitched boxes:** with top-line midpoint M and angle θ, a deck box's centre is M - 0.5·(-sin θ, cos θ); a rail wall's centre is M + (h/2)·(-sin θ, cos θ). Boxes meet exactly at the kink lines.
- **`VB_Col_MuseumRail_k`** (k 0-15): chords (5.9, 7.5, 0.6) at r 14.22, θ = 11.25° + 22.5°k, Y 6.75, ry = -(θ + 90°).
- **`VB_Col_Perimeter_k`:** chords ≤ 7 on r 25.6 over θ 26.75°-136.8°, 163.2°-259° and 281°-333.25°, size (chord + 0.2, 3.5, 0.6), Y 4.75. The landings stay **open** ([Collision proxies that respect visible openings](../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/Collision%20proxies%20that%20respect%20visible%20openings.md)).
- **`VB_Col_Bore_k`** (anti-flyer shell): a 16-gon round the tunnel axis, x 186-270, boxes (84, 14, 1) at radius 35.1, φ = 22.5°k from the crown. **Omit the five lowest** (φ 135°-225°): anyone who gets under the deck falls to the void and GroundGuard returns them to Spawn, rather than being trapped in the invert.

**Wall heights:** 7.5 = R6 jump 6.37 (JumpPower 50) + 1.1. The lead measures the highest-jumping hero in Play and raises every 7.5 wall to that jump + 1 if needed. The outside rails stay 3.5 tall (chapter 08 policy: deliberate abyss jumps respawn).

No collision on: bore, rock skirt, halo rig, flood poles, BM257.

## 13. Previews

**Render setup:**

- Eevee (Blender 4.4) with `use_backface_culling = True` on **every** material.
- World `#05060A`; volume scatter density 0.004 in `#2A2F4A` (stand-in for Atmosphere).
- View transform Standard; brightest Neon ≤ 0.95.
- A 5-stud R6 proxy in every shot.

| ID | Camera (local) | Look at | FOV (vertical) | Size | Purpose |
|---|---|---|---|---|---|
| **P1** | **(65, 8.5, 0)** (master sight line) | (158, 22.4, -33.9) = yaw 20° N of E, pitch +8° | 55 | 2000 × 1022 (ref3 aspect) | **Beside ref3** |
| P2 | same | same | 70 (Roblox default) | 1920 × 1080 | Player view |
| P3 | (20, 16, -44) | (190, 30, -36) | 50 | 2000 × 1022 | ref3's ramp lean |
| P4 | (205, 28.9, -35), eye on the ramp | (115, 4.2, -35) | 70 | 1920 × 1080 | Emblem wings, descending |
| P5 | (175, 16.9, -35), eye on the ramp | (300, 40, -35) | 70 | 1920 × 1080 | Depth illusion |
| P6 | (115, 56.5, -88), gantry balcony | (115, 4.2, -35) | 70 | 1920 × 1080 | Emblem reward |
| P7 | (98, 8.5, -16), walk ring | (115, 6, -35); R6 proxy at (106, 3, -20) | 70 | 1920 × 1080 | Scale |
| P8 | Ortho top, centre (190, 200, -35), scale 320 | n/a | n/a | 2000 × 1000 | Plan vs §3.4 |

**Expected P1 framing:** waterfall ≈ 27% from the left; car ≈ 38%, just below centre; ring centre ≈ 54% across and 39% down.

**Honest difference from ref3:** the master camera stands *south* of the bay axis, so the ramp leans the opposite way to ref3. P3 shows ref3's exact lean as supporting evidence; the owner compares P1. Save `out/previews/P1_vs_ref3.png` side by side.

## 14. Acceptance checklist

Evidence for each item is a file, a screenshot or a measured number, recorded pass/fail in `out/SELF_GRADE.md`.

**Layout**
1. Manifest and truth centres match §3-§6 within ±0.1: turntable top 3.00 ±0.02, inlay 4.20, car pivot (115, 4.15, -35) at yaw -90°.
2. Deck top 17.4 ±0.2 at x 190 and 40.00 at the gate; width 24.
3. A script check on the collision JSON shows **no walkable surface over 22°** (ramp 21.80 ±0.1) and **no kink over 11.4°**.
4. Bore r 34 up to x 262, then the taper to 31; C1-C4 and the 14 ribs exactly as listed.
5. Ruling V-1 is signed off by the lead, or escalated to the owner, before the blockout.

**Geometry**
6. ≤ 70,000 tris; every object under 10k; 28 MeshParts; BM257 unchanged at 9,932.
7. ZFIGHT 0 / NEAR 0, alone and merged with chapter 01's and chapter 02's neighbours.
8. Backface-culled P1, P4 and P5: no holes, bore facing inward, no void at the collar or the tunnel end.
9. Zoomed crops (C1 rim in P1, a rib in P5, the halo in P7) show no facets, and the bevels catch highlights.
10. P1: the plate pattern and both tyre tracks read on the lower ramp.

**Tunnel**
11. P5: at least 9 ring arcs visible, stepping darker G1 > G2 > G3; the far glow is unclipped; the deck's end is hidden; no cone reading.
12. The light curtain reads as a barrier from 30 studs, without flicker.

**Turntable and car**
13. All 13 BM257 clones present, originals untouched, textures not black, Neon colours as §7.4, front wheels at -12°.
14. P7: the car is 4.6 R6 heights long and the canopy is above the R6 head.
15. Headlight pools land on the run-out; P1 shows a specular streak on the hood, canopy or fins and a soft key-light pool on the inlay.
16. P4 and P6 show the emblem wings either side of the car, with the LED aligned at every spin angle.
17. Spin at 3°/s: two clients agree within 1°, no server script runs, the car does not wobble, collision is unchanged, and the hum is gone after setting 0.

**Play (Studio, the lead)**
18. Route V ([World acceptance routes](../../../14%20Studio%20Production/Knowledge/Development/World%20design/World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md)) passes with no snags, no hop at Ease 2 and no camera pop: Spawn → deck NE → W bridge → a lap of the ring → run-out → up to the gate → turn → down at sprint 26 and blur 36 → N landing → gantry base.
19. Nobody can cross the museum rail on foot or pass the gate. A 3.2 s flight cannot escape the bore except downwards (void → Spawn).
20. The perimeter rail is open exactly at the three landings, and a deliberate jump from an outside rail respawns at Spawn.
21. Zip aim assist never locks onto the car, the halo or the bore.

**Lighting and performance**
22. The bay has exactly 4 lights (1 shadowed), 9 Beams, 2 emitters (≤ 76 live) and 2 loops.
23. In a P2 Studio screenshot, no channel on the ring lights, headlights or key hotspot exceeds 245 sRGB.
24. A dark-costumed R6 on the walk ring reads against the key-light pool and LED ring without glowing ([Dark-map character separation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md)).
25. 60 fps at P2 and inside the tunnel at P5, where fog and shaft Beams overlap ([Transparency overlap investigation](../../../10%20Optimization%20and%20QA/Development%20Studies/Performance/Transparency%20overlap%20investigation.md)).
26. RenderFidelity Precise is set by the lead at import on the collar, ribs and BM257 body (it is plugin-only, never set at runtime), and the VehicleBay sits inside the Persistent map.

**Reference and paperwork**
27. P1 beside ref3: the owner can point to the ring, the stepped collar, the receding arcs, the panelled ramp climbing into the bore, the parked Batmobile, the waterfall on the left, the stalactites over the ring and the haze, each in a comparable place and proportion.
28. RECEIPTS lines for every §2 group, the Figma link and moderation check, and `truth.json`, `collision.json`, `anchors.json` and `zfight_report.json` are all present.
29. SELF_GRADE lists the remaining differences honestly, at least the P1 lean, each with its next fix.
