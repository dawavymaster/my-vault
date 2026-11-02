---
title: Slanted health meter geometry
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R080
---
# Slanted health meter geometry

Reference image: **1120 × 307 pixels**. [Original image](../Media/R080/reference.png) · [Coordinate review grid](../Media/R080/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Slanted health meter geometry](../Media/R080/reference.png)

## The visible geometry problem

The 1120 by 307 source shows two gold-outlined slanted meters. The upper meter is full green health, labeled with the character name at the left and current/max health at the right. The lower meter has a small gold fill and a centered ten-percent label. Both outlines are parallelogram-like, but the fills have visibly rectangular ends. The upper green area leaves dark triangular spaces near the angled border, while the lower gold block has a stepped-looking right edge. This is a particularly useful negative reference: the mismatch is visible even though the colors and typography broadly belong to the intended HUD style.

The gold frame has multiple value bands, including a bright outer highlight and darker inner structure. Those bands imply a rigid physical housing. The fill should appear contained by that housing, but its straight vertical edges undermine the illusion. The viewer does not need to consciously identify a clipping error to notice the lack of finish. The essential correction is geometric consistency between the border, the interior track and the fill. Adding bloom, a stronger gradient or animated sparkles would not resolve the shape relationship. Surface polish only helps after the silhouette and containment are correct.

## Information hierarchy

The health name and numeric value occupy opposite ends of the upper meter, leaving the middle available for the fill to communicate quantity. A separate ultimate phrase appears between the two bars. In the supplied crop, that phrase comes close to the lower edge of the health housing, and its strong outline contributes visual congestion in the narrow gap. A future design should reserve a clear label region rather than allow text to straddle competing boundaries. This is especially important when character names or ultimate names are longer than the example. Alignment should be tested with the roster's extremes, not only with a short name.

The lower percentage sits at the center of the complete track, not the small filled segment. That is a sensible choice because the text remains stable as the value changes. A stable label gives the eye a fixed place to read while the fill provides peripheral information. However, the dark track must maintain enough contrast behind that label at every state. A very bright full ultimate could make the same text treatment less legible. Test empty, low, half, nearly full and full states with actual artwork and effects behind the HUD, rather than reviewing only the easiest static value.

## Fill construction and gradient

The desired fill can be understood as the intersection of a slanted interior shape and a horizontal amount window. The shape defines the housing; the amount window defines the current value. This conceptual separation prevents the outline itself from changing angle as the amount decreases. At full health the fill should reach the intended inner corners. At low health it should still occupy the correct vertical band without leaking outside the track. The exact implementation depends on available image masking and layout behavior. A prototype should compare a shape asset, clipping arrangement and any necessary edge-cap treatment before selecting the final approach.

The requested darker-bottom treatment should reinforce volume without implying a second value. Use a controlled vertical color transition that preserves the health identity across the entire bar. The top can feel illuminated and the lower region more recessed, but neither should become so dark that remaining health looks absent. For gold ultimate charge, the gradient can suggest a warm metallic or energetic surface while staying distinct from the gold frame. The frame and fill need different value behavior: one is a stable container, the other a changing quantity. Identical brightness can visually merge them and make the boundary harder to perceive.

## Damage trail behavior

The owner's requested red damage segment adds a second temporal layer. The immediate health value should update promptly, while a red segment briefly preserves the previous extent and then slides toward the new value. The red region represents health just lost, not a separate resource or a second prediction of damage. Its endpoints must use the same containment geometry as the main fill. Otherwise the effect will highlight the original clipping problem every time damage occurs. Keep the numeric value tied to authoritative health while the trail is a presentation-only interpolation of the difference.

Repeated hits require explicit rules. If damage arrives before the previous trail finishes, the trail should continue from its current visible extent or another documented state, not jump backward unpredictably. Healing needs a separate treatment so a stale red segment does not imply ongoing damage. Character replacement, respawn and maximum-health changes should reset or rescale the presentation safely. These behaviors cannot be verified from the screenshot, but they are necessary acceptance cases for a polished implementation. A visually attractive animation that misrepresents health under rapid combat is a quality failure even if it looks smooth in a single-hit demonstration.

## Figma and runtime handoff

In Figma, create the outline, inner track, health fill, damage trail and text as separate named layers. Use one shared geometric definition for the slanted interior. Record the reference viewport, padding, stroke widths and intended scaling rules. Compare the fill at several fixed percentages before prototyping the animation. A full-size screenshot can show whether edges align, but the editable design should provide the actual production measurements. Do not infer those values from the compressed crop and describe the result as an exact reconstruction. Preserve the original image as evidence and mark any proposed dimensions as design decisions.

The final gameplay check should include bright and dark maps, small screens, rapid damage, healing, death, respawn and switching between characters with different maximum health. Inspect the first and last visible pixels at the angled ends, particularly at very low charge. Confirm that the red segment never exceeds the track and that the numeric text remains stable during animation. The reference's value lies in the precision of the defect: a small mismatch between fill and frame can make an otherwise recognizable HUD feel unfinished. Correct geometry, honest state representation and restrained motion provide a stronger improvement than adding more decoration.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
