---
title: Trading interface
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R097
---
# Trading interface

Reference image: **1284 × 794 pixels**. [Original image](../Media/R097/reference.jpeg) · [Coordinate review grid](../Media/R097/coordinate_grid.jpg). Creator/source: snow. [Source context](https://devforum.roblox.com/t/open-metatablesnow-uiux-design-portfolio-2-years-of-experience/3656083). Source page/screenshot date: 2026-07-11T07:36:55.875Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Trading interface](../Media/R097/reference.jpeg)

## Visible information architecture
The trading concept uses tall, nearly black translucent panels over a softened teal and green background. The left panel is an inventory list. A profile strip above it shows an avatar, a username, and several large numeric statistics. Tabs labeled Inventory and Wishlist sit above a search field. Three visible inventory rows contain a small item thumbnail, an item name, numeric indicators, and occasional status symbols. To the right, separate tall panels display details for individual collectible items. A partial additional column at the far right suggests a wider comparison surface.

Each item panel begins with a compact identity strip, then Overview and Owners tabs. The overview contains paired metadata fields such as type, total copies, available copies, average daily sales, acronym, RAP after sale, hoarded percentage, and trend. A colored status strip appears below. One item has an amber Projected Limited warning; another has a blue Rare Limited label. Lower boxes contain value, RAP, best price, demand, and a prose description. The source is dense with small gray type and thin dividers, and the repeated dark surfaces leave a large quiet area below the content.

## What the reference demonstrates
The useful pattern is progressive detail within a comparison workspace. The inventory remains visible while multiple selected items can be inspected side by side. Consistent field positions allow a knowledgeable user to compare like with like. The colored status strips interrupt the otherwise subdued palette and draw attention to exceptional conditions. Small thumbnails support identification without dominating the numbers. This is a strong information-density study for an expert-facing tool, although it is not automatically appropriate for a casual combat game's main menu.

The numbers and labels in the image are historical portfolio content, not current market data or verified valuations. Several abbreviations assume specialist knowledge. The term RAP may be familiar to a trading audience but would be unclear to many new players. A SMASH interface should not borrow such jargon unless the underlying system truly uses it and explains it. The source also does not show an actual exchange confirmation, acceptance state, or completed trade. It should be cataloged as an inventory and item-analysis interface rather than proof of a safe trading transaction flow.

## Contrast and reading order
The dark panel system creates a serious dashboard mood, but the low-contrast gray text is a potential readability problem. Fine dividers and icons become hard to distinguish against the near-black interior, especially when the background varies. The colored warnings are easier to locate than the ordinary field labels. A production design should test text contrast from actual rendered colors and include real device viewing conditions. The screenshot cannot supply the original alpha values or all compositing layers, so do not claim a precise contrast ratio without measuring the final pixels.

Reading order could be improved by grouping related facts more explicitly. Identity, ownership, availability, and valuation are different questions. A new player benefits from short group labels and concise explanations. The current paired columns are compact but can encourage scanning across unrelated metrics. Keep the most decision-relevant facts near the top, and move specialized history into a secondary view. If the user compares two items, align the same fields vertically across both panels and clearly distinguish unavailable data from a genuine zero.

## Application to the character database
The side-by-side detail pattern is useful for a development-facing hero comparison tool. A designer could compare movement speed, health, ability range, role, silhouette notes, and source provenance across two characters. Unlike the source's trading metrics, these fields should distinguish authored design targets from measured runtime values. A stale spreadsheet number should not look identical to a live server value. Include a last-verified date and a route to the relevant hero note or implementation record. The visual hierarchy should make uncertainty visible without drowning the user in warnings.

For a player-facing collection, reduce the density. Display identity, ownership, role, core statistics, and an obvious action. Move detailed balance history and reference provenance into developer tools. A fighting game's hero selection should help a player choose and understand a character quickly, not require reading a dashboard of specialist metrics. The reference teaches a valuable comparison structure, but its content load must be adapted to the audience and moment of use.

## State and transaction design
If any actual trading feature is built later, design the agreement state separately from this inspection layout. Both parties need to see the exact items and quantities, and any change must invalidate a previous acceptance. A final confirmation should be based on authoritative current data. This is an interaction requirement, not evidence about the source's implementation. Do not infer secure behavior from a lock icon, a badge, or a polished panel. The visual interface and the transaction system require different kinds of verification.

For the comparison view itself, preserve selection when a filter changes, explain empty results, and keep the search scope clear. A Wishlist tab should show whether it is editing preferences or filtering inventory. The partial fourth column needs a clear scroll affordance and a stable way to return to the first panel. On a small display, replace simultaneous columns with a focused detail page or a controlled compare mode. Simply shrinking all text would make the dashboard unusable.

## Figma construction and testing
Build reusable identity headers, metric pairs, status banners, inventory rows, and prose sections. Use auto layout so optional fields do not leave arbitrary holes. Provide variants for unknown, loading, unavailable, and changed values. Test very large numbers and long character names. The existing Inked Steel system can support this kind of dense view through restrained gold headings and charcoal surfaces, but it still needs stronger text hierarchy than the source's uniformly dim labels.

Validate by asking users to compare two specific facts, locate a warning, explain a missing value, and return to the original inventory position. Measure wrong interpretations as well as task time. The reference is useful for structured expert comparison and status emphasis. Its limitations are low ordinary-text contrast, assumed specialist vocabulary, and absent transaction evidence. Preserve those limitations in the knowledge base so a future assistant learns the appropriate pattern without mistaking visual complexity for dependable product behavior.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
