---
title: Map review checklist
tags: [maps, review, checklist, acceptance, qa, research, track-n]
date: 2026-10-25
---
# Map review checklist

## Purpose
One scored checklist for reviewing any SMASH arena: a new map, a polish pass, or a lighting change. It combines this track's notes into evidence-based gates, in the spirit of track F's [pre-ship visual acceptance checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md). Each item says what evidence proves it.

## Mechanism (own words)
- **Checklists work when items are concrete and observable.** Each item names the evidence that proves it.
- **The checklist is a gate.** Any "fail" in the Must group blocks acceptance, matching the project rule that no visual completion claim rests on code execution or a self-awarded score.
- **Motion is required.** Stills can't prove motion; for maps, a walk or fight capture is required.

## Application to Smash Universe
**Evidence pack to collect first:**
1. A top-down plan with pockets, routes, spawns and callouts.
2. 8 gameplay-camera views (from spawns and pocket centres).
3. Roof and high views.
4. A 20 to 30 s fight capture per pocket.
5. Three-dummy shots per pocket (black, mid, white).
6. Screenshots at quality 2 and 10.
7. The lighting audit output ([69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md)).
8. The perf capture card ([57](57%20Map%20performance%20measurement%20protocol.md)).

**A. Must pass (any fail blocks)**

| # | Check | Evidence | Note |
|---|---|---|---|
| A1 | No void, gap or skybox seam from any roof or edge | 360-degree roof shots | [10](10%20Edges%20boundaries%20and%20out-of-bounds.md) |
| A2 | Barrier = plain animated energy wall + ceiling, at least 10 studs from fight space | plan + shots | [10](10%20Edges%20boundaries%20and%20out-of-bounds.md) |
| A3 | Out-of-bounds catch exists | script reference | [10](10%20Edges%20boundaries%20and%20out-of-bounds.md) |
| A4 | Spawns ≥ players + 2, two exits each, none visible from roofs or long lanes | plan + raycast list | [09](09%20Spawn%20safety%20and%20spawn%20placement.md) |
| A5 | No dead ends; every pocket has 2 or more links | bubble diagram | [08](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md) |
| A6 | Dummy test: ΔL ≥ 30 for 2 of 3 dummies and ≥ 20 for the third, in every pocket, at quality 10 **and** 2 | dummy shots + luma numbers | [33](33%20Value%20structure%20fighter%20versus%20background.md) |
| A7 | No blinding white or heavy bloom; no halo across a dummy silhouette | shots | [42](42%20Bloom%20without%20blinding.md) |
| A8 | Characters not recoloured or glowing from map lighting (cape hue shift < 5 degrees) | dummy shots | [43](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md) |
| A9 | Every texture with letters passes moderation (no links, hashtags, phone numbers, banned topics) | texture list | [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) |
| A10 | No Z-fighting or flicker in the motion capture | capture | owner rule |
| A11 | Collision matches visuals; no stuck spots (stuck events = 0 in playtest) | playtest log | [54](54%20Part%20settings%20collision%20fidelity%20and%20query%20flags.md) |
| A12 | Holds target fps in the fight-plus-ultimates scenario on the baseline device | perf card | [57](57%20Map%20performance%20measurement%20protocol.md) |

**B. Should pass (each fail needs a written reason)**

| # | Check | Note |
|---|---|---|
| B1 | Walkable area per fighter 8k to 15k studs² (FFA), or pockets exist | [01](01%20Arena%20size%20versus%20player%20count.md) |
| B2 | Metrics follow the size sheet (doors 8×12, combat alleys ≥ 14, pocket ceilings ≥ 18) | [03](03%20Building%20metrics%20for%20SMASH%20arenas.md) |
| B3 | Camera pop-ins under 1 per minute in pockets | [04](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md) |
| B4 | No sightline over 150 studs without a break; lanes have side approaches | [05](05%20Sightlines%20and%20ranged%20versus%20melee%20balance.md) |
| B5 | At most 3 planes per area; roofs have 2+ ways up | [07](07%20Verticality%20and%20floor%20planes.md) |
| B6 | Camping audit has no "fix" spots left | [13](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) |
| B7 | Global landmark visible from all spawns; callouts written | [15](15%20Landmarks%20callouts%20and%20orientation.md) |
| B8 | Floor calm: no saturated decoration in the fight band; tiling not visible | [19](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) |
| B9 | Accent pixels ≤ 5 % in the fight band | [34](34%20Palette%20limits%20and%20accent%20rules%20per%20map.md) |
| B10 | Lighting matches the recipe within agreed tolerances (audit output) | [69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md) |
| B11 | ≤ 4 shadowed local lights visible per pocket; no decorative lights with shadows | [45](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) |
| B12 | Repeated meshes share a MeshId; packages used for kit pieces | [51](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) |
| B13 | Transparency layers ≤ 2 over large view areas | [55](55%20Transparency%20overdraw%20and%20foliage.md) |
| B14 | Hazards (if any) telegraph ≥ 1.5 s, are toggleable, and pause during ultimates | [11](11%20Stage%20hazards%20that%20stay%20fair.md) |
| B15 | Stage-legality rubric has no 2s (if the map enters a competitive pool) | [21](21%20Stage%20legality%20as%20a%20map%20rubric.md) |

**C. Polish (taste, owner decides)**
- C1: Style card followed (notes 27 to 32).
- C2: Art fatigue: no repeated clutter clusters in one view ([59](59%20Fighting%20art%20fatigue%20and%20kit-bashing.md)).
- C3: Cutscene camera positions reserved ([24](24%20Injustice-style%203D%20arenas%20transitions%20and%20interactables.md)).
- C4: Wind direction consistent across clouds, grass and particles ([41](41%20Dynamic%20clouds%20and%20global%20wind.md)).

**Reporting format:**
- List each item as PASS, FAIL or UNVERIFIED, with an evidence file path.
- Never mark PASS without the evidence.
- Put unverified items in [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md).

## Failure checklist (for the review itself)
- [ ] PASS marked from memory or code, not evidence.
- [ ] Only maximum-quality screenshots.
- [ ] No motion capture.
- [ ] Beauty shots counted as evidence.
- [ ] Unverified items not logged.

## Sources (what was read)
- This track's notes (linked per item) and their sources.
- Vault: track F [30 Pre-ship visual acceptance checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md) and [28 Checklist design](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/28%20Checklist%20design.md); [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md); [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- The thresholds inherit the evidence limits of the linked notes. Most are untested proposals that should be recalibrated after the first real review.

## Next exercise
Run the full checklist on Metropolis using existing captures. Record PASS, FAIL or UNVERIFIED per item, and calibrate any threshold that seems wrong.

Related: [71 Claude prompt pack for arena maps and lighting](71%20Claude%20prompt%20pack%20for%20arena%20maps%20and%20lighting.md) · [16 Spatial composition over shot composition](16%20Spatial%20composition%20over%20shot%20composition.md) · [18 Greybox playtest protocol](18%20Greybox%20playtest%20protocol.md) · [INDEX](INDEX.md)
