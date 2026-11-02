---
title: Bloxburg desktop concept
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R095
---
# Bloxburg desktop concept

Reference image: **1342 × 791 pixels**. [Original image](../Media/R095/reference.jpeg) · [Coordinate review grid](../Media/R095/coordinate_grid.jpg). Creator/source: snow. [Source context](https://devforum.roblox.com/t/open-metatablesnow-uiux-design-portfolio-2-years-of-experience/3656083). Source page/screenshot date: 2026-07-11T07:36:55.875Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Bloxburg desktop concept](../Media/R095/reference.jpeg)

## Visible composition and provenance
This desktop building-interface image is a creator's Bloxburg-inspired concept, not a verified capture of the current shipped Bloxburg interface. A blurred landscape of trees, distant terrain, and blue sky occupies most of the canvas. Along the bottom, a dense matrix of small white rounded buttons uses blue outline icons and blue text. A separate vertical toolbar runs down the right edge. A short row of utility buttons sits at the lower right. Repeated faint creator watermarks remain visible across the image and belong to the portfolio presentation.

The leftmost bottom group contains Building, Decorate, and Inventory, followed by two compact currency displays. Adjacent columns list categories such as Bloxbux, New!, All, Windows, Walls, Wall Trims, Vehicles, Trash, Structural, Stairs, Roofs, Pools, Pillars, Paths, Mailboxes, Hatches, Garden, Floor, Fireplaces, and Fences. The far-right category column is partly constrained in the displayed arrangement, with some labels visibly shortened or cropped. The right toolbar includes recognizable undo and redo arrows near the top, a grid symbol, several tool symbols, a home-like icon, a move cross, and a light or sun symbol farther down.

## Appeal and tradeoffs
The white buttons create a clean, airy contrast with the environmental background. Blue line icons feel technical without becoming severe. Category buttons share a consistent height and internal icon-to-label relationship, which makes the large menu feel organized rather than randomly scattered. Most of the upper screen remains available for the world view. This is a useful design intention for a building tool: controls stay near the edges while the object being edited can remain visible in the center.

The density also reveals a tradeoff. Many categories are visible at once, reducing the need to open nested menus, but the player must scan a broad field of nearly equal controls. Building, Decorate, and Inventory have semantic importance, yet their visual treatment is close to that of the smaller object categories. The image does not clearly demonstrate a strong selected-category state. A new player could understand that many options exist without knowing which level of the hierarchy they are currently using. Visual consistency must be balanced with meaningful priority.

## Creator-facing application
This reference is more useful for an editor, loadout builder, or environment customization flow than for an active combat HUD. A fighting game's moment-to-moment interface should not inherit dozens of equal buttons simply because the grid is tidy. For SMASH development tools, however, a bottom category shelf could support prop placement, cinematic asset browsing, or environment dressing. The central viewport would remain the work area, while contextual tools could appear only after an object is selected. The categories should reflect actual user tasks rather than the folder structure of imported assets.

A two-level hierarchy would help: first choose a major mode, then display the relevant categories. Distinguish navigation from actions that alter an object. Undo and redo belong to a persistent utility area because they are useful across modes. Destructive actions such as deleting a selected object should be visually and spatially distinct from category changes. The reference's red cross near the bottom right could mean close or cancel; the still cannot establish its function. A production interface needs a label or context that removes that ambiguity.

## Label resilience
Short labels are easy in a mockup, but real category names and translations can be longer. The cropped rightmost labels are a concrete warning against letting a fixed-width grid conceal important text. Decide whether the category shelf scrolls horizontally, wraps, or switches to a compact menu at a defined width. A visible partial next item can suggest scrolling, but only if the interaction is intentional and the remaining content is reachable. Cropping text without an affordance simply looks broken.

Use icon and text together for categories that are easy to confuse. Walls, wall trims, structural pieces, pillars, and fences can share similar silhouettes at small sizes. A tooltip helps mouse users, but touch and controller users need equivalent labels on focus or selection. Search may be more efficient than another layer of category buttons when the asset library becomes large. If search is introduced, preserve the selected object and placement state while the user finds a different part. Tool discovery should not repeatedly reset the user's work.

## Figma prototype structure
Build the bottom shelf from a major-mode column, a category collection, and a currency summary rather than one giant image. Use repeated button components with default, hover, focused, selected, disabled, and loading states. Model icon size and text padding as shared variables. Prototype the narrowest intended viewport early, including a long translation and a category with a two-word name. Keep the right toolbar in a separate anchored container so changes to the bottom shelf do not accidentally shift the tool stack.

For a SMASH editor extension, use the project's dark metal palette and gold focus indicators while retaining the reference's restrained icon style. Avoid applying dramatic comic effects to every editor control; editing benefits from stable, quiet surfaces. A selected tool can have a persistent highlight and a clear name near the viewport. Tiny status changes, such as snapping enabled or local versus world axes, deserve visible indicators because they change the meaning of a drag. The source image does not show these states, so they are requirements derived from the intended task.

## World interaction and testing
The blur behind the controls is useful for a portfolio image, but a live building workflow must show enough world detail to place objects accurately. Do not copy the heavy blur into active editing without testing its impact. The interface should allow the user to see contact points, alignment, and collisions. A temporary menu overlay can soften the background, while the placement state should restore a clear scene. Camera movement and object manipulation also need distinct input rules so dragging a handle does not unexpectedly orbit the camera.

Test a complete small task: find a wall, place it, rotate it, undo, change material, and delete it. Record whether the user can find each control and whether the viewport stays readable. Repeat with controller or touch if those modes are intended. The concept's strongest contribution is a compact edge-based tool arrangement that leaves the center open. Its limitations are equally instructive: weak hierarchy among many categories, unresolved active states, and labels that need stronger responsive handling before the layout can support dependable editing.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)
- [Controlled comparisons and useful conclusions](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
