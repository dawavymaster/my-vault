---
title: Hero selection density
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R082
---
# Hero selection density

Reference image: **1516 × 885 pixels**. [Original image](../Media/R082/reference.png) · [Coordinate review grid](../Media/R082/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Hero selection density](../Media/R082/reference.png)

## Historical screen and layout

This 1516 by 885 screenshot records a SMASH Universe hero-selection screen from the October 12 reference set. It shows a large charcoal window with a tan-gold header, currency and round statistics at the top, a search field and rarity legend above a six-card grid, and a detail panel on the right. The lower navigation row remains visible inside the same overall frame. This is historical evidence, not proof of the current live UI. Its value is that it exposes the project's own hierarchy and spacing problems in context, making it possible to compare future work against an actual baseline rather than a vague demand for more polish.

The left grid gives each hero a large rounded card with a gold structural frame and a colored background. Character renders are varied enough to create personality: the visible heroes differ in pose, silhouette and scale. Names sit at the top, ownership labels below them, and heart/fist values along the bottom. The right panel identifies the selected hero, shows a larger render and an equipped state, then lists abilities in a compact text block. The division is clear, but the amount of unused space differs sharply. The grid is dense and active, while the detail panel has long quiet stretches that make its most useful information feel underdeveloped.

## Search, rarity and scanning

The search bar spans the grid width, which establishes it as a roster-level tool. A thin rarity strip beneath it lists several categories in their assigned colors. Because that strip is visually small, it may function more as a legend than as a discoverable filter. The screenshot does not demonstrate whether the labels are clickable. A production design should settle that distinction. If they are filters, they need clear selected and deselected states, input focus and enough hit area. If they are only a key, they should not resemble a row of tabs that promises interaction. Appearance and behavior must agree.

Six cards are visible, so the first screen offers a manageable sample while implying a much larger roster through the search text. The main scanning task is to identify a hero by name and body, then compare ownership and broad attributes. Repeating a large status word on every card adds useful information but also consumes attention. The equipped hero should be immediately distinguishable from other unlocked heroes without requiring a color-memory test. A small persistent marker can provide that distinction while preserving the rarity background. Avoid using the same green emphasis for every favorable state if it makes equipped, unlocked and claimable look interchangeable.

## Detail panel priorities

The selected character render is relatively small within its dark field. Increasing detail does not necessarily mean enlarging every label; it means deciding what the player needs to understand before equipping. A useful panel could prioritize role, representative ability images, input mapping and concise behavioral descriptions. The screenshot's ability text is dense and plain compared with the expressive cards beside it. That mismatch makes the right side feel like supporting documentation rather than part of the same polished product. Any improvement should retain the actual move names and type semantics, with icons or diagrams serving comprehension rather than replacing accurate descriptions.

The health value shown on the card must agree with the selected hero's detail and gameplay values. The historical project audit noted a discrepancy elsewhere, and the important lesson is to avoid duplicated display data. A UI can be visually consistent while being numerically inconsistent, which damages trust more than a missing bevel. Bind the card and detail panel to the same authoritative character definition. For research purposes, record the visible numbers as part of the screenshot, but do not treat them as current balance values. A future implementation should compare the live data before modifying any card or statistics display.

## Figma reconstruction and layout

Build the screen around a deliberate column relationship: a roster browser and an inspection panel. Give each a clear minimum width and define how they adapt on a narrow screen. On a phone, a separate detail view may be more usable than compressing both columns until the text becomes tiny. The desktop design can use a consistent grid with controlled card aspect ratios, while the detail panel uses vertical spacing based on information groups. A clean layout should remain coherent with zero search results, one result, a long roster, and a character whose description is substantially longer than the example.

The approved Inked Steel surface can deepen the current charcoal-and-gold language without changing the functional structure. Place material highlights on the frame and selected objects, not behind every paragraph. Retain rarity colors while reducing unnecessary flat empty areas through meaningful content and better render framing. Do not fill empty space with ornamental lines simply because it exists. Sometimes the correct change is to make the panel smaller or give the character more space. Figma components should separate card state, rarity, portrait, stats and selection so that a visual revision can propagate across the roster without manual per-hero adjustments.

## Full-screen conflicts and testing

The bottom row contains navigation, auxiliary actions and a round countdown occupying nearby space. The countdown overlaps the visual territory of the shop control, weakening both messages. This is not a problem that a more detailed icon can fix. Reserve distinct regions for navigation and match state, and define what happens when a round begins while the player is browsing. The owner's current match-menu restriction remains authoritative. Research should not reopen a prohibited menu during gameplay. A reliable transition closes or suspends the selection flow predictably and preserves the player's intended choice where appropriate.

Test roster tasks with real users or a scripted review: find a named hero, filter by rarity, identify the equipped hero, inspect an ability, and return to the previous selection. Include long names, locked heroes, empty searches and rapid repeated selection. Confirm that the render updates without stale information and that the selected card remains visible after filtering. The appeal of the screenshot lies in its recognizable character cards and coherent palette. The main improvement opportunity is to make the inspection side, state semantics and navigation boundaries as deliberate as the card artwork, turning a promising visual shell into a dependable selection workflow.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
