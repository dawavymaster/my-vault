---
title: Ability key hierarchy
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R079
---
# Ability key hierarchy

Reference image: **435 × 277 pixels**. [Original image](../Media/R079/reference.png) · [Coordinate review grid](../Media/R079/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Ability key hierarchy](../Media/R079/reference.png)

## What the crop establishes

This small 435 by 277 reference isolates two ability cards beneath a slanted charge meter. The cards are dark, tall and rectangular with soft-looking highlights near their upper edges. Each key appears in a raised tab overlapping the top boundary. The left label is compact, while the right label wraps onto two larger lines. The meter above is nearly empty and shows zero percent at its center. Because the crop contains only this local group, it cannot establish the original screen size, full HUD placement or behavior. It is valuable as a study of compact input labeling and the relationship between a shared resource and individual actions.

The key tabs visually sit in front of the cards. Their upper position makes them likely to be noticed before the ability names, which is useful when the player's immediate question is which input to press. The names occupy the body and use white text with thick dark outlines. The two labels are not treated identically in apparent size: the shorter phrase remains small while the two-word action is much larger. That difference may be intentional, but it is a warning for component design. If every label auto-fits independently, typography can imply different importance even when the abilities should be peers.

## Surface and silhouette

The meter's gold outline forms a parallelogram, with angled ends and a dark translucent interior. Its long horizontal silhouette contrasts with the upright ability cards. That separation of shape helps distinguish a continuous quantity from discrete actions. The card surfaces have broad diagonal light and shadow regions rather than busy illustrative textures. At this small scale, large value changes remain readable while fine detail would disappear. The source therefore supports an important material lesson: convincing depth in a compact HUD often comes from a few controlled gradients and overlaps, not from adding many high-frequency scratches or small decorative bolts.

The outer edges of the cards and key tabs are dark enough to separate them from the muted background. Yet the bottom of the crop cuts close to the cards, and the source does not show how much clearance exists below them in the complete screen. A future layout should reserve space for the entire visual group, including shadows and focus indicators. Measuring only the rectangular card bounds can create collisions when a key tab or glow extends beyond them. The interaction rectangle, visible art rectangle and safe-area rectangle are three related but distinct quantities that should be recorded in the handoff.

## Ability states and information priority

The screenshot shows names and inputs but not cooldown numbers, disabled states or activation feedback. Those states determine whether the design remains useful during combat. A ready ability should be recognizable without reading a paragraph. A cooling ability should communicate remaining time and be visually different from an ability that is unavailable because of range, resource or character state. If all unavailable conditions become a gray overlay, players may not understand what they can do to recover. Use a compact visual vocabulary that distinguishes time-based waiting from a contextual requirement, while avoiding a separate warning label on every card.

SMASH Universe already assigns ability-type colors to the top and bottom edges of its black cards. That rule should remain distinct from readiness. A ranged ability should not lose its identity merely because it is cooling down. Instead, reduce emphasis in the body, show a consistent countdown or mask, and preserve enough of the type accent to remain recognizable. The owner has also specified text-size exceptions for combat cards, so an external reference does not authorize a global typography change. The useful exercise is to improve hierarchy within those constraints, not to replace the approved card language with a different game's layout.

## Figma construction exercise

Build a card component with separate layers for the background art, input tab, ability name, type accents, cooldown treatment and focus state. Author representative short and long names. Keep the input tab's attachment point stable across variants. The label area should have a defined maximum number of lines and a deliberate fallback for unusually long text. Avoid squeezing every string down until it technically fits. If the name cannot remain readable at the approved size, the content strategy may need an abbreviated combat label with a full description elsewhere. That is a product-writing decision to document, not a hidden rendering workaround.

Construct the slanted meter as a reusable shape system. Its outline and fill should share a compatible silhouette, and its text should remain legible at empty, half and full states. The percentage can sit above the fill so changing color does not require changing text position. Keep decorative shadows outside the clipping container. Test a narrow layout where the meter's angled ends might consume a larger fraction of its usable width. The intended percent should represent the same resource in every view, with a single source of truth rather than a manually animated label that drifts from the underlying value.

## Proposed motion and testing

On activation, a brief press response can confirm the input, followed by a clear cooldown state. The visual should respond quickly enough to feel connected to the player's action, but it must not claim a successful ability when the server rejects it. Distinguish input acknowledgment from confirmed effect. When the resource becomes ready, a single short edge sweep or pulse can attract attention; a permanent flashing border would compete with combat. These are proposed motion rules. The still alone cannot establish the original easing, animation duration or audio behavior, and none should be presented as measured evidence.

Test the component with rapid repeated input, interrupted abilities, character switching and temporary loss of control. Ensure the key prompt changes correctly for touch or controller input instead of showing a keyboard letter everywhere. Review the card over bright effects and dark terrain, since the same white text outline can look adequate in a neutral crop and fail during a large ultimate. The appeal of this reference is the compact physical relationship between key and action. Its transferable lesson is a stable, glanceable input hierarchy supported by a restrained material treatment and carefully distinguished runtime states.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

Compare the evidence with:

- [Input labels state meaning and mobile space](../../../../14%20Studio%20Production/Knowledge/Comparisons/Input%20labels%20state%20meaning%20and%20mobile%20space.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R085 Settings interaction clarity](R085%20Settings%20interaction%20clarity.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R096 Bloxburg mobile concept](R096%20Bloxburg%20mobile%20concept.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
