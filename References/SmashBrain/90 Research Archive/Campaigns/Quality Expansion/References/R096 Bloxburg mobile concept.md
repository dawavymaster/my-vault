---
title: Bloxburg mobile concept
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R096
---
# Bloxburg mobile concept

Reference image: **915 × 459 pixels**. [Original image](../Media/R096/reference.png) · [Coordinate review grid](../Media/R096/coordinate_grid.jpg). Creator/source: snow. [Source context](https://devforum.roblox.com/t/open-metatablesnow-uiux-design-portfolio-2-years-of-experience/3656083). Source page/screenshot date: 2026-07-11T07:36:55.875Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Bloxburg mobile concept](../Media/R096/reference.png)

## Inspected mobile composition
This image presents the building concept inside a landscape phone-shaped frame. It is a portfolio mockup rather than proof of a functioning mobile build. The same blurred landscape and white buttons seen in the desktop study remain, but the toolbar has moved from the right edge to a horizontal strip near the top. The lower portion contains four visible columns of category buttons. A narrow utility stack on the right contains a red cross, trash can, paint roller, and palette. The black device frame and repeated creator watermark are presentation elements, not game controls.

The first column shows Building, Decorate, and Inventory with two currency boxes below. The second shows Bloxbux, New!, All, and Windows. The third shows Walls, Wall Trims, Vehicles, and Trash. The fourth includes Structural, Stairs, Roofs, and Pools. The top toolbar repeats undo, redo, grid, several tool symbols, a home-like symbol, an outward arrow, movement arrows, a sun-like symbol, and a final architectural tool. Compared with the desktop version, fewer categories are visible at once and the buttons occupy a much larger fraction of the screen.

## Responsive lessons
The important change is rearrangement rather than uniform shrinking. Moving the toolbar to the top retains a relatively large control size while making room for the bottom categories. This is a sound direction for a device adaptation: a phone has different reach zones and less room for peripheral tool stacks than a desktop monitor. However, the still does not demonstrate whether the remaining categories scroll, paginate, or open through another control. That missing behavior must be resolved before treating the mobile layout as complete.

The four-column shelf is readable in the source image, but it consumes substantial vertical space. The editable world is reduced to the band between the top toolbar and bottom categories. A player placing a tall wall or adjusting a roof could need more vertical context. The design should therefore support collapsing the category shelf after an item is selected. A compact placement bar can then expose only the relevant transform and confirmation controls. This is a proposed improvement based on the visible space allocation, not observed behavior in the mockup.

## Thumb reach and accidental input
Landscape touch interfaces must account for hands covering the lower corners. The bottom-left currency boxes and bottom-right utility stack are close to likely grip zones. That placement can be convenient for frequent actions but risky for destructive ones. The red cross and trash icon need clear meanings and adequate separation. A user should not delete an object while trying to close a menu. The image alone cannot establish target sizes in physical units, because the displayed phone frame is illustrative and the real device dimensions are unknown.

Prototype the layout on representative devices at actual display size. Test left-handed and right-handed use, a player with small hands, and a player holding the phone loosely while moving the camera. Avoid assuming that a button is comfortable because it looks large on a desktop preview. Touch feedback should occur immediately under the finger, but the selected tool name should also be visible outside the obscured area. For precision placement, provide a way to make small adjustments without requiring the finger to cover the exact contact point.

## Interaction state requirements
The mobile design needs a consistent relationship between browsing, placing, and editing an existing object. Browsing can occupy more screen space because the user is choosing an asset. Placement should expose the world and a small set of context controls. Editing should clearly indicate the selected object and active transformation mode. Undo and redo can remain available throughout, but their disabled states must be apparent when there is no history. A change of mode should preserve the user's camera position unless there is a specific reason to move it.

The source uses many icons without labels in the upper toolbar. Familiar undo and redo symbols are relatively easy to recognize; the other symbols can be less obvious. A short label on focus or first use can reduce guessing. Because touch has no persistent hover, do not rely on desktop tooltips as the only explanation. A long press can reveal help only if it does not conflict with dragging or placement. The simplest frequent tools should remain immediately accessible, while advanced options can live behind a clearly named menu.

## Figma and Roblox handoff
Create a mobile frame variant that reuses the same category and tool components as desktop, but give it a distinct layout rule. Record which elements move, collapse, or disappear at each supported width. Do not produce unrelated desktop and mobile drawings that drift in wording and behavior. Use real long category labels in both variants. The partly constrained right edge should be tested with all categories, not just the first four visible columns. A design is responsive only when the complete content remains reachable.

For a SMASH cinematic or map-editing tool, retain the open central viewport principle and use project colors. Build a small prototype that exposes camera orbit, object selection, placement, rotation, and undo. Test it with a detailed environment rather than a permanently blurred backdrop. The source's blur is useful for isolating the UI in a portfolio, but active editing requires visible geometry. The interface should never hide a collision or attachment error behind decorative softness.

## Validation and reuse boundary
Run the same task on desktop and mobile: choose a prop, place it next to a wall, rotate it, change its material, undo once, and finish. Compare completion time, accidental taps, and how often the camera becomes obstructed. Then test a small viewport and a device with an unusual safe area. Verify that every hidden category can still be found. The design's strongest lesson is that responsive adaptation changes control arrangement to preserve usability. Its unresolved lesson is how to reclaim the world view during precision work. Keep this note paired with the desktop concept so future designers compare actual task flow across devices rather than treating the two images as independent decoration.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)
- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)

Compare the evidence with:

- [Input labels state meaning and mobile space](../../../../14%20Studio%20Production/Knowledge/Comparisons/Input%20labels%20state%20meaning%20and%20mobile%20space.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R079 Ability key hierarchy](R079%20Ability%20key%20hierarchy.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R085 Settings interaction clarity](R085%20Settings%20interaction%20clarity.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
