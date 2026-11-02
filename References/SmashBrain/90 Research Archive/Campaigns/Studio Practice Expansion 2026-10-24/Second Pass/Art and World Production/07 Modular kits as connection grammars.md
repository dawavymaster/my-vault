---
title: Modular kits as connection grammars
date: 2026-10-24
tags: [smash, environment, modular-kits, modeling]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Modular kits as connection grammars

## Primary source

Joel Burgess and Nathan Purkeypile's authored [Skyrim modular-design account](https://www.gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design) treats kits as systems and describes early proof pieces, dimensional rules and stress tests before detailed art. I read its process and technical sections. Its example dimensions and engine workflow are historical Bethesda choices, not SMASH specifications. The connection contract below is an original adaptation for Blender-authored arena assets.

## A kit is more than repeated objects

A collection of attractive walls is not a reliable kit until its pieces connect predictably. Define the grammar: which faces are interfaces, which dimensions must match, which rotations are permitted and which combinations are unsupported. This makes the kit useful to a designer or agent who did not model it. Without a grammar, every placement becomes a new modeling decision.

Separate the grid footprint from the walkable area. Wall thickness, recesses and external decoration occupy space even when the player cannot enter it. A corridor that fits a grid on paper may overlap an adjacent corridor if its ornament extends beyond the intended footprint. Plan both structural bounds and decorative overhangs.

## Proof kit procedure

Begin with a small functional set: straight segment, inner corner, outer corner, opening, end cap and vertical transition if required. Model these in Blender with simple materials and named origins. Do not build a large finished collection until this set demonstrates the intended connection rules. Use a clear unit convention and document the conversion expected at import.

Create a connection table. Each piece identifies its compatible interfaces, orientation, floor elevation, wall thickness and expected collision role. Add a simple assembly diagram and a sample layout. Names should describe function rather than cryptic production shorthand. If an agent must inspect every mesh to find a corner, the library is not ready for efficient reuse.

Stress the grammar with loops, adjacent rooms, stacked floors and mixed segment lengths. Record gaps and overlaps. A special filler piece can be appropriate, but it should not conceal an inconsistent fundamental dimension. Determine whether the grammar is wrong or whether the requested assembly is intentionally unsupported.

## Worked SMASH exercise

Design a hypothetical Gotham rooftop-service kit. It includes parapet straights, corner pieces, a stairwell entrance and a utility enclosure. The first proof loop leaves a gap where two corners meet. Before adding a thin filler strip, inspect origin placement and footprint dimensions. A local patch can proliferate across every rooftop and make future changes unpredictable.

Now place two service passages beside each other. Exterior trim that looked harmless in isolation may intersect the neighboring wall. Either reserve space for it inside the footprint, create a clearly labeled overhang variant, or limit that combination explicitly. Do not rely on future users to notice hidden intersections after placement.

Bring an approved R6 envelope into the proof layout for scale review without changing its animation. Check doorway height, shoulder clearance, camera room and expected combat spacing. A visually believable human corridor may still be unsuitable for the game's movement and camera. Fliers require their own route review while preserving their existing behavior.

Only after these tests should the art pass add surface detail, trims and wear. Every added projection must respect the established interfaces. A beautiful corner whose trim breaks all adjoining pieces is a regression. Keep the proof layout as a permanent kit regression scene rather than deleting it once the first screenshot looks good.

## Failure modes and acceptance

Reject a kit delivered without origins, units or supported connections. Reject endless bespoke patch pieces caused by inconsistent footprints. Watch for zero-thickness floors, coplanar surfaces, mirrored labels, inaccessible openings and collision shapes that disagree with the visual grammar.

Acceptance requires a stranger to assemble the sample layout using the documented rules, plus successful loop and adjacency tests. Import/runtime behavior remains a separate check when implementation is authorized. This study did not create or import a kit.

## Claude direction

“Build the smallest proof kit that can demonstrate the connection grammar. Document interfaces, origins and dimensions. Stress loops, adjacency and vertical transitions before detailed art. Repair systemic mismatches at their source and preserve a regression layout for later revisions.”

Related: [Reuse and stories](08%20Reuse%20without%20repeated%20stories.md), [Collision silhouettes](05%20Collision%20silhouettes%20for%20fair%20arenas.md), [Panel interfaces](11%20Reusable%20panels%20and%20trim%20interfaces.md), [Index](INDEX.md).
