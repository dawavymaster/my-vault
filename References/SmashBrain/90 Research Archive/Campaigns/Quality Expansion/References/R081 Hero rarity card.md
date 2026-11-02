---
title: Hero rarity card
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R081
---
# Hero rarity card

Reference image: **1290 × 1658 pixels**. [Original image](../Media/R081/reference.webp) · [Coordinate review grid](../Media/R081/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Hero rarity card](../Media/R081/reference.webp)

## Card composition

The 1290 by 1658 source is a tall character card with a red patterned background, a rounded gold frame and a large silver armored figure. The name and level occupy the upper-left corner, while a row of stars and a small helmet-like symbol sit along the bottom. A large numeral closes the lower-right corner. The character occupies the central and lower-middle space, with a weapon extending behind its shoulder. The card is immediately readable as a collectible object because its physical border, portrait and compact statistics are arranged as a single unit. The exact game and original editable design are not established by this supplied crop.

The figure's bright silver armor separates strongly from the warm red background. Blue facial or visor accents provide a small cool focal point near the upper center of the body. The pose is broad and slightly asymmetric: one arm and shoulder form a larger mass, while the weapon creates a diagonal behind the head. That diagonal keeps the figure from appearing like a neutral mannequin. The dark halftone pattern becomes more noticeable toward the lower-left background, adding comic texture without covering the most important facial area. These are useful compositional observations, not evidence that the original artist used a particular shader, render engine or lighting rig.

## Character framing and silhouette

The card demonstrates how a block-bodied character can feel substantial without requiring a realistic human silhouette. Large shoulder plates, forearms and boots create clear masses. Bright edge highlights describe the armor's planes, while darker seams separate overlapping pieces. At card scale, those broad material transitions matter more than tiny engravings. A SMASH Universe hero render should preserve the same priority: recognizable head, readable torso, intentional pose and clear relation to signature equipment. A weapon can reinforce identity, but it should not become the largest or brightest object at the expense of the hero, especially in a roster where some characters have unusually long props.

The figure sits close enough to the lower information row that its feet help anchor the composition. There is little wasted vertical space, yet the upper name region remains distinct. This balance is particularly relevant to the owner's preference for dense hero cards with varied poses. A render cannot simply be centered by its bounding box. Long swords, capes or wings can shift that box away from the body. The camera should be composed around the character's visible mass, then checked against neighboring cards. Two heroes can use different poses while still sharing a consistent apparent body scale and eye-line range.

## What to inherit and reject

The owner has explicitly rejected star ratings for SMASH Universe hero cards, so the visible star row is a reference feature to analyze rather than copy. The same applies to the source's particular numerical labels. Use the approved heart and fist statistics and the project's rarity labels. This illustrates an important research discipline: a reference can be valuable for framing, materials and density while containing product conventions that are inappropriate for the destination. Treating a screenshot as a complete specification would carry unwanted rules into the game. The research note should identify the transferable visual mechanism and the elements that conflict with existing decisions.

The gold frame is also not automatically a rarity signal. In the project's current language, rarity is primarily communicated through established background colors and labels. If every card receives a gold structural border, gold cannot simultaneously serve as an exclusive indicator of Legendary rarity without additional differentiation. Separate the stable brand frame from variable rarity treatment. The source's red background could imply power, danger or category, but the screenshot alone does not resolve that meaning. In SMASH Universe, red already corresponds to Mythical, so the final card should use the authoritative rarity data rather than assigning colors based on how dramatic a character appears.

## Render and Figma workflow

Prepare the hero render as an isolated image with a reliable transparent boundary. Use the real approved Roblox model, clothing and accessories, rather than a generic illustration substituted for convenience. Establish a repeatable camera setup and light direction, then allow controlled pose variation. Inspect the silhouette against both a light temporary background and the intended rarity background to catch dark capes, transparent edges and cropped weapons. Rendering every character with identical limb angles would create consistency at the cost of identity. Rendering every character with unrelated camera distances would create variety at the cost of comparison. The target is controlled variation within a stable presentation system.

In Figma, separate the frame, background surface, render, name, status and statistics into components. Allow the name to occupy a predictable maximum region. Test the longest roster names before choosing a font size. Use texture only where it helps depth and does not interfere with the body or small statistics. The halftone can become weaker near text and stronger in empty shadow regions. Keep dynamic labels editable, and avoid flattening the whole card into an image. A card should remain easy to update when health, rarity, ownership or localization changes without requiring another character render or a new decorative asset export.

## Selection states and quality checks

A selected card needs a clear state that does not obscure its rarity. A brighter outer edge, small elevation or explicit selected marker may work better than replacing the entire background. Locked and unavailable states should explain the condition while preserving enough of the hero to remain recognizable. Owned, equipped and selected are different concepts: the player can inspect a character without equipping it, and an owned character may not be available in a particular mode. Design those relationships before animating a hover. The image is static, so these state recommendations are proposed extensions rather than observed features of the source.

Validate the card in a dense roster grid, not only at poster size. Reduce it until it matches the smallest intended device presentation and check the face, name, rarity and two key statistics. Compare large armored heroes, slender heroes, caped heroes and characters with accessories extending beyond the body. Ensure the frame does not crop important identity features and that the character's feet do not collide with the statistics. The reference is appealing because its subject dominates, its materials support the fantasy and its information is compact. The strongest adaptation preserves those priorities while obeying the project's own rarity, typography and statistic rules.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Character identity and version boundaries](../../../../14%20Studio%20Production/Knowledge/Concepts/Character%20identity%20and%20version%20boundaries.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
