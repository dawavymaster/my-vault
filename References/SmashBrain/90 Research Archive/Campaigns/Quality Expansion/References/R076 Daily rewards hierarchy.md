---
title: Daily rewards hierarchy
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R076
---
# Daily rewards hierarchy

Reference image: **1554 × 1045 pixels**. [Original image](../Media/R076/reference.webp) · [Coordinate review grid](../Media/R076/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Daily rewards hierarchy](../Media/R076/reference.webp)

## Composition and visible hierarchy

The daily reward screen organizes seven rewards into an asymmetric calendar. Six green cards form a three-column, two-row block, while the seventh day occupies a taller gold card on the right. That asymmetry communicates a climax without asking the player to read all seven descriptions. The title sits on a broad tan header, the streak sits beside it inside a smaller dark plaque, and a red close control breaks the top-right boundary. The background game remains visible around the panel but is sufficiently soft and dark that it contributes atmosphere rather than competing for attention. The reference is a 1554 by 1045 raster image; apparent positions are judged within that image, not asserted as original editable design values.

The first six cards share a consistent internal order: day number at the upper edge, reward illustration in the middle, and a short quantity description below. Day one adds a green claim action, while day two places a countdown in a similar location. This creates a useful comparison but also a semantic ambiguity: a timer and an action share a button-like container. Someone scanning rapidly could try pressing the countdown. In an improved component system, the waiting state should retain its place while becoming visibly passive through a clock icon, a calmer surface, and an explicit available-in label. Preserving alignment does not require pretending every state is interactive.

## Shapes, light and material

The green cards use a bright upper band and darker body. Radial beams behind the icons concentrate attention on the reward silhouette. Their strongest contrast occurs near the center, so a pale basketball or gift remains legible against green. The card outlines are comparatively thin beside the heavy text outlines. That gives typography authority while retaining separation between neighboring cards. The large day-seven panel repeats the same vocabulary but changes both scale and hue, making the special status redundant across two channels. The rainbow ball provides a third distinction, although copying that exact multicolor treatment into every reward would destroy the hierarchy that makes it effective here.

The large title uses condensed capitals and a dark outline. Its line length nearly fills the left part of the header, so the adjacent streak plaque feels like a secondary annotation rather than another headline. Below the cards, a long progress track contains circular checkpoints. Those circles visually resemble milestones, but the still does not establish how each checkpoint maps to the seven days. A future design should either map them explicitly or simplify the track. A decorative progress system that implies a different number of steps from the calendar would make the interface look more elaborate while conveying less reliable information.

## Interaction and information design

The bottom warning explains the consequence of missing a day. It is very prominent, spanning nearly the panel's full width. This is useful as disclosure, but its visual weight competes with the reward quantities and can make the screen feel punitive. For SMASH Universe, the exact retention policy is a product decision, not a visual detail to inherit. If a streak resets, explain the rule calmly and consistently. If rewards accumulate or have a grace period, the interface must reflect that instead. The design lesson is that behavioral rules belong near the state they govern, while their emotional tone should match the game's intended relationship with the player.

Two large actions sit below the main panel: one green and one gold. Their placement makes them easy to notice, but it also separates them from the reward state they modify. A user could interpret these as the screen's primary purpose instead of an optional acceleration. In a future version, the free claim should remain the clearest useful action for an eligible player. Optional paid actions need explicit cost information and a confirmation flow consistent with the platform. A polished shop or reward screen should make the outcome understandable before interaction; complexity, pressure and hidden consequences are not evidence of higher production quality.

## Figma construction exercise

Rebuild the information architecture first with neutral rectangles. Make one reward-card component with variables for day, reward artwork, quantity and state. Define claimable, waiting, claimed and future variants. The special final reward can use a separate larger component that shares typography and spacing tokens. Use a parent grid for the first six cards and a distinct final column; do not stretch a normal card vertically and assume its internal spacing will remain coherent. Test long reward names, three-digit quantities and localized labels before applying materials. This exposes structural problems while the layout is still cheap to change.

The art pass should use the approved SMASH Universe charcoal and gold vocabulary rather than import this game's green calendar wholesale. Place material details in predictable zones: a small upper highlight, dark recesses behind artwork, and limited halftone away from text. Keep text and action states editable rather than baking them into a screenshot. Build a shadow layer that follows the owner's soft-shadow preference. The source has a particular rendered depth, but it does not prove which engine objects produced that depth. Choose an implementation based on current UI constraints, then compare its exported appearance against the intended Figma frame.

## Motion and validation

A suitable reveal would establish the panel first, then emphasize only the current claimable reward. Briefly animate the reward icon after a successful claim and update the streak and progress together. These are proposed behaviors, not motion observed in this still. Avoid making every ray, icon and checkpoint pulse continuously: simultaneous movement would erase the calendar's useful hierarchy. A small claimed-state transition can feel more deliberate than a large full-screen celebration because it shows exactly which action succeeded and leaves the player oriented for the next choice.

Validate the design with a task rather than asking whether it looks attractive. A new player should identify today's reward, determine whether it is available, understand when the next reward arrives, and close the panel without hunting. Repeat at a small phone viewport and with a controller focus indicator. Check the reward image against its quantity, ensure countdowns do not imply clickable actions, and ensure long text never covers the claim button. The appealing part of this reference is its readable progression toward a special reward. The transferable lesson is purposeful hierarchy supported by consistent components, not the accumulation of glossy borders and bright colors.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
