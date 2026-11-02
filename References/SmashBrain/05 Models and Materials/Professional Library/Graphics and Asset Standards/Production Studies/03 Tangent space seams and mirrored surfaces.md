---
title: "03 Tangent space seams and mirrored surfaces"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 03 Tangent space seams and mirrored surfaces

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Geometry](../glTF/Geometry.md), [Materials](../glTF/Materials.md).

The glTF geometry reference defines normals and four-component tangents, including a sign used for tangent-basis handedness. This matters when investigating a normal map that changes direction across a mirrored region. The standard provides an interchange description; the actual exporter and importer still need a controlled comparison.

Separate geometry, vertex normals, tangent basis, UV layout and texture data in the diagnosis. A dark seam can originate in any of them. Begin with a plain material and inspect the silhouette and shading. Then add the normal map without changing lights. If the defect appears only after the map is added, investigate its interpretation and basis before adding geometry.

Use an asymmetrical test patch with a recognizable raised direction, a mirrored UV region and a deliberate hard edge. Compare source and destination at the same angle. The test should distinguish a flipped normal direction from a seam caused by different smoothing or a changed triangulation. Keep one variable fixed while changing another. A beautiful rotating studio light can hide the exact direction in which the shading fails.

For a physical Batman gadget, a bevel and the normal map should cooperate in describing the form. The map should not pretend that a silhouette-changing ridge exists when the camera sees the object edge-on. Conversely, subdividing the entire prop to repair a local tangent mismatch wastes geometry without addressing the cause.

Record whether triangulation is fixed before baking and whether the receiving pipeline reproduces it. Record mirrored islands and any intentional tangent discontinuity. Do not claim that a global normal recalculation is a universal repair: it can remove an authored split that the bake expects.

Acceptance requires correct appearance on both mirrored and unmirrored regions, under more than one light direction, at the intended viewing distance. Include the plain-material pass and mapped pass. Claude should identify the defective data relationship and demonstrate a localized correction, not report that a smooth-looking viewport proves the export is correct. No tangent or bake test was executed for this note.

Related: [01 Export contracts before visual polish](01%20Export%20contracts%20before%20visual%20polish.md), [02 Color textures versus numerical material maps](02%20Color%20textures%20versus%20numerical%20material%20maps.md), [10 Asset validation that protects artistic intent](10%20Asset%20validation%20that%20protects%20artistic%20intent.md), [Study index](INDEX.md).
