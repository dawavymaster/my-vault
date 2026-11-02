---
title: "Changing only ring color reveals a background tradeoff"
date: 2026-10-16
tags: [vfx, non-mesh, offline-experiment, evidence]
status: offline-tested-runtime-untested
---

# Changing only ring color reveals a background tradeoff

The first diagnostic contact sheet exposes a specific weakness: a pale green ring and yellow-green sparks look luminous against dark blue-gray but lose separation against light blue-gray. The parent reviewer independently observed the same problem. The next experiment therefore changes one declared parameter, the ring color, while preserving motion and alpha. It does not also widen the rim, strengthen the halo, alter spark count or move the camera. Those would be plausible design changes, but combining them would make the cause of any improvement harder to identify.

The original ring sRGB color is 0.42, 1.00, 0.68. The revision uses 0.06, 0.60, 0.25. In this renderer that shared color controls the main rim, its halo and the inner echo. The change is thus one material parameter affecting three related layers, not a modification of only the outermost contour. Spark color remains 0.76, 1.00, 0.50. Sixteen paired comparisons confirm identical alpha arrays and identical numeric states. The original frame file hashes also remain intact. These checks protect the intended experimental boundary rather than assuming that a short edit could not have affected another field.

The comparison sheet shows four matched timestamps, approximately 0.156, 0.313, 0.547 and 0.781 seconds. Its rows are original on dark, revised on dark, original on light and revised on light. Direct inspection shows that the revised green ring separates more clearly from the light background, particularly in the early and middle samples. The same revision looks dimmer on the dark background and carries less of the original luminous impression. The late ring still fades. The pale sparks remain difficult to distinguish on light because their color and alpha were intentionally unchanged.

This is a tradeoff, not an overall visual promotion. The comparison supports choosing a darker rim if the immediate requirement is contrast on this particular light field under normal source-over composition. It does not establish a color that works in every map, with every lighting setup or with an additive effect. The diagnostic compositor converts sRGB values to linear RGB, performs normal source-over, and converts back for display. It does not simulate Roblox LightEmission, device tone mapping or world illumination. A change that helps this preview may behave differently when tested in the intended runtime.

The experiment also leaves the most obvious stylistic limit unresolved. Two concentric circles with evenly centered radial streaks still resemble a HUD or scanning pulse. Better contrast does not create impact direction, asymmetrical breakup, contact with a surface or a character-specific silhouette. A future revision could isolate one of those questions, but this package deliberately stops after its single controlled color change. The useful output is an inspectable pair of artifacts, a recorded observation and a precise unresolved design problem. It should not be filed as a finished combat effect or presented as a demonstrated improvement to the live game.

Evidence: [Matched comparison](Artifacts/color-v1-v2-dark-light.png) · [Revision source](Artifacts/color_revision.py) · [Revision evidence](Artifacts/color-revision-results.json)

Related: [Analytic pulse construction with straight alpha](Analytic%20pulse%20construction%20with%20straight%20alpha.md) · [Translate the sprite experiment into a bounded Roblox test plan](Translate%20the%20sprite%20experiment%20into%20a%20bounded%20Roblox%20test%20plan.md) · [Existing production context](../VFX%20and%20AI/Style%20grammar%20for%20heroes%20sharing%20one%20color.md)
