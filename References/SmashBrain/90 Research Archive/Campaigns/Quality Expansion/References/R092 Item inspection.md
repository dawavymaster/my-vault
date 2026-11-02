---
title: Item inspection
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R092
---
# Item inspection

Reference image: **1920 × 1080 pixels**. [Original image](../Media/R092/reference.jpeg) · [Coordinate review grid](../Media/R092/coordinate_grid.jpg). Creator/source: candy. [Source context](https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967). Source page/screenshot date: 2026-10-04T08:40:40.927Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Item inspection](../Media/R092/reference.jpeg)

## Visible composition
The item window sits over a heavily softened outdoor scene with green trees, blue sky, and blocklike buildings. A pale pink panel with black outlines and red corner accents separates the menu from the environment. A red ITEMS plaque overlaps its upper left edge, and a diamond-shaped red close control projects from the upper right. The left portion contains six compact item cards in two rows of three. The right portion is a larger detail card. Above the window, a separate horizontal progress bar reads 67%, with arrow controls on either side. Below it, a colorful navigation row includes WORLDS, DAILY, ITEMS, SHOP, and POWER UP.

The first two small cards show a cubelike orange animal with rounded ears and a light muzzle. Both have PET NAME as placeholder text. One green action reads VIEW and the next reads VIEWING. Four other cards show a white padlock over a muted animal shape and a dark LOCKED label. The detail card repeats the animal at a larger size, displays Uncommon in green, and lists five horizontal statistics: Weight, Grip, Kick, Rope Length, and Health, each with the same visible value of 67. A dark LOCKED action sits beneath them. A large blue jump button remains visible on the lower right.

## Appeal and hierarchy
The artwork is friendly because nearly every border is rounded, the panel is light, and the central animal has a simple readable face. Red accents define the window boundary without covering the content. Green is reserved mainly for active viewing controls, rarity, and filled statistics, creating an immediate association with availability or improvement. The muted locked cards still show enough of the object to suggest collection goals. The enlarged detail panel gives selection a clear destination rather than requiring another full-screen page.

This image also contains ambiguous state relationships. The enlarged animal looks similar to the available item cards, but the bottom detail action says LOCKED. It may represent a different item, yet the placeholder names and repeated art do not establish that. The five equal statistics may be layout test values rather than a meaningful build. These ambiguities matter because attractive collection interfaces can hide unclear ownership logic. A production design must tell the player whether an item is owned, selected for inspection, equipped, or unavailable, and each term must describe a different state.

## Applying the collection pattern
SMASH Universe can use the collection-to-detail relationship without adopting the cartoon pet styling. A left hero grid and right selected hero panel already fit the project's needs. Strengthen that pattern by making the selected card and the detail heading agree through a name, portrait, and persistent selection outline. If a locked hero can be previewed, label its acquisition condition explicitly. If a hero is owned but not equipped, the action should say EQUIP. An equipped hero should have a stable equipped state rather than continuing to look like an unpressed purchase button.

The green statistics are useful examples of rapid comparison, but every bar must have a defined meaning. Health can be displayed as an actual number. A subjective mobility rating should not look like a precise percentage unless a consistent scale has been established. Distinguish base values from temporary modifiers and cosmetic attributes. Avoid filling every statistic to the same fraction merely to produce a tidy mockup. Unequal real values, missing data, and long labels are essential design test cases. The underlying character note and current game data remain the source of truth.

## Focus and input
The visible jump button raises an important interaction question: does gameplay remain active behind the inventory? The screenshot cannot answer it. A finished interface needs an explicit policy. If inventory use pauses only the local interaction layer, movement and combat inputs must be handled deliberately. A player tapping near the detail panel should not accidentally jump, attack, or equip a different character through an overlapping control. If a battle can continue while the menu is open, communicate that through the interface and keep closing immediate and reliable.

Controller navigation should move within the six-card grid before entering the detail action. The selected card should remain visible after scrolling. On mobile, the enlarged detail panel may need to become a separate step rather than reducing both panes to unreadable miniatures. Preserve a back path to the same collection position. Hover cannot be the only way to discover an item name or lock condition. Touch and controller users need the same essential information through selection and focus. These behaviors are proposed requirements, since the source supplies a static composition only.

## Component construction
Create separate components for the item card, lock state, stat row, window chrome, and bottom navigation item. Put text and icons in auto-layout containers so a translated label does not collide with the border. Model inspection and ownership as separate variant properties: an item can be selected and locked at the same time. Avoid one giant variant name that conflates all possible combinations. Use real sample data for a small hero, a broad hero, a caped hero, and a character with a large weapon to test portrait crops.

For Inked Steel, the panel becomes charcoal, the emphasis becomes restrained gold, and typography follows the current project rules. Keep the white-space logic and clear division between collection and detail. Preserve rarity color as a limited indicator, not a full-screen wash. The detail render can animate with a subtle breathing pose only after the static silhouette is legible. A selected thumbnail should respond immediately; any longer preview animation must be cancelable and must not delay equipping. Do not infer an animation implementation from this still.

## Validation
Test whether a player can explain the difference between VIEWING and EQUIPPED without help. Then test a locked hero with a known unlock path, an owned hero with no loaded portrait, and a hero whose ability text is twice the usual length. Check whether the selection outline survives bright and dark thumbnails. Confirm that modal focus prevents hidden gameplay controls from accepting unintended input. The reference is valuable for approachable collection hierarchy and compact detail presentation. Its placeholder names, repeated statistics, and uncertain locked state are precisely the details a rigorous production workflow should resolve before calling the design complete.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Shot purpose and spatial continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Shot%20purpose%20and%20spatial%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
