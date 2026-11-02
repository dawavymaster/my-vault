---
title: "15 Model texture memory and LOD as separate budgets"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 15 Model texture memory and LOD as separate budgets

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Geometry](../glTF/Geometry.md), [Texture Data](../glTF/Texture%20Data.md), [glCompressedTexImage2D](../OpenGL/glCompressedTexImage2D.md).

Geometry and texture data have different representations and different costs. A compressed texture file's download size is not automatically its runtime memory footprint, and fewer triangles do not automatically mean a cheaper complete asset. The source references explain data organization; actual memory and rendering behavior still require measurement in the target engine.

Build an asset budget sheet that separates geometry, material count, texture dimensions and formats, visible instance count, collision representation and animation complexity. Record source-file size and observed runtime measurements in different columns. Do not mix them into a single impressive-looking number.

Define detail tiers by the information visible at intended distances. Preserve silhouette, major openings and identity features before fine surface noise. A distant building may need its characteristic roofline while losing tiny vents. A close cinematic prop may justify more geometric curvature at the silhouette, but that does not make every background copy a close-up asset.

For texture reduction, compare material boundaries and readable symbols at the actual camera scale. Avoid shrinking every map equally without considering its job. A normal map, large color region and small readable label have different failure modes. Test whether an atlas reduces practical complexity or creates unwanted coupling among assets and mip borders.

For a fighting arena, include the number of distinct characters and their effects in the memory scenario. A single hero asset that loads successfully alone is not evidence that a full match will remain stable. Check initial load, repeated character changes and transitions if the implementation supports them. Record whether resources are released or retained intentionally.

Acceptance requires a clear quality target, measured resource behavior and visual comparisons at each tier. Claude should report which information was removed and which remained. Do not set a universal polygon cap from this standards library, and do not claim that a downloaded reference corpus itself improves runtime optimization. No memory or LOD test was executed here.

Related: [05 Texture sampling at production distances](05%20Texture%20sampling%20at%20production%20distances.md), [16 Diagnose CPU GPU and waiting before optimization](16%20Diagnose%20CPU%20GPU%20and%20waiting%20before%20optimization.md), [17 Effects concurrency admission and graceful degradation](17%20Effects%20concurrency%20admission%20and%20graceful%20degradation.md), [Study index](INDEX.md).
