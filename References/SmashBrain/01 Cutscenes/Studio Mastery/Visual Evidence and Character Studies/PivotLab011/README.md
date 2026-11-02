---
title: Rigid pivot path diagnostic
tags: [animation, blender, r6, experiment, evidence]
date: 2026-10-26
---
# Rigid pivot path diagnostic

Original background Blender4.4.3 experiment with six rigid cubes and assumed R6-like proportions. A sole-center marker should stay at one declared ground point while root yaw turns90degrees over48frames at60fps. The other leg is held clear. Both cases use linear scalar location and Euler-Z curves; only the root path differs.

| Case | Keys per root channel | Maximum marker error at193 quarter-frame samples | Maximum at integer frames |
| --- | ---: | ---: | ---: |
| Endpoint-linear | 2 | 0.1464465792 | 0.1464465792 |
| Per-frame compensated | 49 | 0.0000669776 | 0.0000001333 |

Errors are arbitrary Blender study units. Both endpoint errors are below0.00000006. The compensated path uses r(t)=p-R(t)c. Integer samples cannot reveal all interpolation error: quarter-frame evaluation still finds a small residual between compensated keys. This does not mean more keys automatically improve artistic animation.

![Endpoint-linear comparison](endpoint-linear-sheet.jpg)

![Compensated comparison](per-frame-compensated-sheet.jpg)

Final18 raw renders were inspected through these two sheets. An earlier floor-top offset was corrected to0 before rerendering the same18 files; those overwritten versions are not additional outputs. The red cross sits at0.005 above the plane for visibility. Three assertion groups passed;386 evaluated transforms are samples, not386 separate tests.

This holds one sole-center pivot, not a stationary whole sole surface. The sole corners intentionally rotate. It does not establish balance, dynamic physics, gait quality, full-speed appeal, actual production R6 joints, export/import behavior or game correctness. No audio or continuous playback was reviewed. The small measured residual is supported by the numeric trace, not pixel precision in these sheets.

The [two-case results](result.json), [reproduction script](experiment.py), [endpoint scene](endpoint-linear.blend) and [compensated scene](per-frame-compensated.blend) retain the evidence. The script writes into this study's directory and should run only in a separate factory-startup background Blender process. Any Blender autosave backups are not new distinct evidence. No chart was produced because the plotting dependency was unavailable; no dependency was installed.

Related: [Endpoint counterexample](../42%20Matching%20endpoints%20can%20hide%20a%20sliding%20pivot.md), [Fractional-frame and transfer study](../43%20A%20contact%20fix%20must%20survive%20fractional%20frames%20and%20transfer.md), [Review packet](../49%20An%20animation%20handoff%20needs%20a%20known-bad%20example.md), [Visual index](../INDEX.md).
