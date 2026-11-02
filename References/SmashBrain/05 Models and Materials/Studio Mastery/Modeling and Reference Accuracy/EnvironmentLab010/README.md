---
title: Static environment visibility diagnostic
tags: [blender, experiment, environment, evidence]
date: 2026-10-26
---
# Static environment visibility diagnostic

Original factory-startup Blender4.4.3 background experiment; six saved scenes, six beauty renders, six scene masks and two isolated-character masks. Fourteen raw renders were inspected through two assembled sheets. The sheets are not additional renders.

![Beauty comparisons](comparison.png)

![Visibility masks](masks.png)

Foreground geometry leaves69.62% of the actor silhouette visible in the hero view and78.80% in the return view. Clear/raised cases measure100%. Raised boxes visibly lack support, demonstrating why silhouette visibility is not an overall art grade. Mask denominator, threshold, camera/settings and file hashes are in [results](result.json).

This is a static cube dummy, not a production R6 rig or imported scene. No animation, collision, player testing, engine performance, live changes or Claude evaluation. Whole-body area does not measure hand/foot importance or internal material separation.

Related: [Occlusion study](../12%20Foreground%20detail%20can%20erase%20the%20pose%20being%20reviewed.md), [Metric counterexample](../13%20A%20visibility%20score%20does%20not%20grade%20environment%20art.md), [Modeling index](../INDEX.md).
