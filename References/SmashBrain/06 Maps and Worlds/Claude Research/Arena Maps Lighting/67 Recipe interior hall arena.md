---
title: Recipe - interior hall arena
tags: [recipe, lighting, interior, layout, preset, maps, research, track-n]
date: 2026-10-25
---
# Recipe: interior hall arena

## Purpose
A reusable recipe for an indoor SMASH arena: a Hall of Justice battle variant, a S.T.A.R. Labs atrium, or a Safehouse-style interior. Indoor spaces need their own metrics (ceilings, camera), their own lighting (no sun) and a room structure.

## Mechanism (own words)
**Lighting indoors**
- Light is mostly local and motivated (downlights, skylights, screens).
- `Ambient` controls the occluded interior.
- The sky only enters through openings.

**Lessons applied**
- **Chill Out:** named rooms with clear jobs, power positions with flanks, and friction only in connectors.
- **D6 lighting:** an area with a focal point in each room, framed doorways.
- **Batcave and Valorant:** "light the floor" and "not too dark".

## Application to Smash Universe
**Layout (proposal, about 200 × 160 studs, 6 fighters):**

| Room | Size | Job | Feature |
|---|---|---|---|
| Atrium (pocket) | 70 × 70, ceiling 30 with a skylight | main brawl | central round pedestal (statue or holo-globe) as cover; mezzanine ring at 10 studs with 3 stair or ramp accesses |
| Gallery (lane) | 100 × 16, ceiling 20 | ranged duels | display plinths every 16 studs as beam breaks; side doors to the lab |
| Lab (pocket) | 50 × 50, ceiling 18 | close quarters | breakable glass partitions (readable as breakable, [12](12%20Interactables%20and%20destructible%20props.md)), equipment cover at 3 and 7 studs |
| Service corridors (connectors) | 10 wide, ceiling 12 to 14 | flanks and friction | loop from the lab to the atrium back side |
| Spawns | 8, in alcoves off the corridors | — | two exits each |

**Metrics:** ceilings 18 or more in pockets (jump plus camera), 12 to 14 only in connectors ([03](03%20Building%20metrics%20for%20SMASH%20arenas.md), [04](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md)).

**Lighting (zone preset, daytime outside):**

| Property | Value |
|---|---|
| ClockTime | 13 |
| Brightness | 2.0 |
| Ambient | (60, 62, 68) |
| OutdoorAmbient | (110, 118, 130) |
| ColorShift_Top | (255, 245, 230) |
| EnvironmentDiffuseScale | 0.4 |
| EnvironmentSpecularScale | 0.6 |
| ExposureCompensation | 0.1 |
| ShadowSoftness | 0.3 |

**Atmosphere:** Density 0.15, Offset 0, Haze 0.5, Color (220, 225, 235). Only a slight depth veil in the big atrium.

**Local lights:**

| Light | Settings |
|---|---|
| Atrium skylight shaft | the sun through the skylight does the key. Optionally add a SpotLight Face Bottom from the skylight frame, Angle 60, Range 50, Brightness 1.5, Shadows true |
| Downlight grid | SpotLights Face Bottom, Angle 70, Range 40, Brightness 2.5, Color (255, 244, 228), every 24 studs. In each pocket, the 2 to 4 over the centre have Shadows true; the rest false |
| Door frames (D6 focal frame) | pairs of SurfaceLights on the door jambs, Range 12, Brightness 1, Shadows false |
| Wall wash (path) | SurfaceLights at the wall base facing up, Range 16, Brightness 0.8, along the gallery |
| Screens / holo | emissive masks EmissiveStrength 1 to 1.5, tinted Justice League blue (130, 170, 230); never pure white |

**Post-effects:** Bloom 0.3 / 20 / 1.4. ColorCorrection Contrast 0.05, Saturation 0, TintColor (252, 252, 255). No SunRays.

**Acceptance checks:**
- Floors luma 90 to 150 under the grid.
- No room darker than about 60 on its floor.
- Dummies pass ΔL in every room.
- Camera pop-ins under 1 per minute in the atrium and lab.

## Failure checklist
- [ ] Pockets with ceilings under 18.
- [ ] All downlights casting shadows (could be 30+).
- [ ] Rooms without a job.
- [ ] Glass partitions that look permanent.
- [ ] Unlit corridors that become pitch black at low quality.

## Sources (what was read)
- Builds on notes [26](26%20Chill%20Out%20lessons%20friction%20rooms%20and%20power%20positions.md), [36](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md), [45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) and [03](03%20Building%20metrics%20for%20SMASH%20arenas.md), with their sources (the Level Design Book's Chill Out, Lighting and D6 pages; Roblox light sources and performance docs).
- Vault: [Hall of Justice Lobby](../../SMASH%20Maps/Hall%20of%20Justice%20Lobby.md), [Safehouse](../../SMASH%20Maps/Safehouse.md).

## Evidence limits
- A hypothetical template. It doesn't describe an existing SMASH map.

## Next exercise
Compare the Safehouse layout with this room table and list mismatches (ceiling heights, spawn exits, connector friction).

Related: [26 Chill Out lessons](26%20Chill%20Out%20lessons%20friction%20rooms%20and%20power%20positions.md) · [36 Lighting passes](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
