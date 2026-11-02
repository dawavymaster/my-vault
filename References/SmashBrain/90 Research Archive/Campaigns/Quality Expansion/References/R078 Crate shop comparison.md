---
title: Crate shop comparison
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R078
---
# Crate shop comparison

Reference image: **1162 × 810 pixels**. [Original image](../Media/R078/reference.webp) · [Coordinate review grid](../Media/R078/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Crate shop comparison](../Media/R078/reference.webp)

## Composition and comparison

The shop reference is a 1162 by 810 raster containing three large product cards inside a dark framed window. A fourth colored strip is visible at the right edge, and a horizontal scrollbar appears below, suggesting additional content beyond the current view. The first three cards are differentiated by blue, red and tan upper accents. Each presents an illustration, a title over or near the artwork, an odds box, a gold currency action and a green premium-currency action. The large shop heading and overlapping red close control provide orientation. The repeated structure makes comparison possible because the information appears in the same order on every card.

The artwork is the emotional entry point. Characters and bright effects sell the category before the player reads the probabilities. A white inner frame separates each image from the dark card body. Below, the odds panel is another dark rectangle with a pale border, creating a second level of enclosure. This nesting can be useful, but it also produces many competing edges. In an adaptation, retain the grouping that clarifies a choice and remove borders that merely repeat it. Too many equal-weight outlines can flatten the hierarchy, making a small information box appear as important as the entire product.

## Typography and semantic color

The condensed uppercase headings fit the energetic sports presentation. Text uses strong light-dark contrast and outlined silhouettes, while some category and probability labels use saturated colors. The visual language needs careful interpretation: color can indicate category, rarity, currency or action, and those meanings should not conflict. Here, gold and green distinguish purchase methods while the upper accents distinguish merchandise. For SMASH Universe, rarity colors already have fixed meanings. A gold action should not accidentally imply that every purchasable item is Legendary, and a green button should not imply that a premium transaction is a free claim.

The visible odds text deserves an explicit design review. In the first two cards, the displayed percentages do not visually account for a complete distribution on their own. A screenshot cannot establish whether another category or rule exists elsewhere. The correct lesson is to verify the complete product data before reproducing the layout. Never infer missing probability values from appearance or normalize them silently. A quality interface must agree with the actual reward table. The project's currently approved pack odds should come from its authoritative data, with the UI formatting those values rather than maintaining a second manually typed version.

## Actions and disclosure

The gold price buttons are larger than the green premium buttons, and small question-mark controls sit alongside the gold actions. This creates a natural primary-secondary relationship, but a question mark is ambiguous without contextual behavior. It might explain odds, contents, ownership, or currency. A better prototype specifies that purpose and tests whether a player can find it. If the information is necessary to understand the purchase, it should not be hidden exclusively behind a tiny icon. Essential cost and outcome information belongs in the main decision area; supplementary explanations can use a disclosure control with an accessible label.

The repeated two-button pattern also raises a state problem. What appears when the player cannot afford either option? What if the item is already owned, temporarily unavailable, or cannot be purchased on a device? Those are not decorative variations. Each changes the player's next action. Design the states before polishing the normal card. Preserve card height and alignment when the button label changes from a price to owned or unavailable. Do not use the same gold purchase styling for an equip action; the existing SMASH Universe shop audit already identified that ambiguity. Attractive consistency should support semantic clarity rather than conceal differences.

## Figma reconstruction exercise

Begin with a product-card component whose content slots are artwork, category, title, probability summary, primary action and secondary action. Use explicit spacing variables and consistent image aspect ratios. Let the title accommodate a long localized name without overlapping the character's face. The odds block should support a variable number of rows without pushing the price outside the card. Test the widest currency string and a nonnumeric ownership state. Build the scroll container as a separate component so the card's visual measurements are not distorted by scrollbar padding or by a partially visible next card.

Apply the approved metal surface and gold bevel only after the information layout works. The source uses slanted highlights and dark diagonal texture; those details create energy but are secondary to the comparison grid. Halftone or grain should avoid the smallest text. Keep price labels native and editable. Export stable decorative frames separately from dynamic information, and record the intended scaling behavior of corners and borders. A source raster cannot reveal whether its original author used nine-slice assets, gradients or nested frames, so the reconstruction should state the chosen method as a new implementation decision rather than an observed fact.

## Behavior, appeal and quality checks

A short card hover could raise the artwork slightly and strengthen the actionable button, while a selection state could reveal a larger preview. These are proposed interactions, not motion visible in the screenshot. Keep the purchase response unambiguous: acknowledge the selected item, wait for the authoritative result, then update ownership and currency together. A failed transaction should leave the player oriented and explain what happened. Animation that celebrates before a purchase succeeds can create a visually polished but misleading experience. The sequencing of feedback is part of interface quality, not a separate engineering concern added afterward.

Test this reference's design logic with comparison tasks. Ask a player to identify the category they want, compare two costs, explain the reward distribution, and leave without purchasing. Repeat with a controller and a small viewport. Confirm that the partly exposed next card actually communicates horizontal scrolling; some players may interpret it as clipping. The strongest transferable feature is the consistent product anatomy. The weakest potential inheritance is using more visual decoration as a substitute for trustworthy product information. A successful adaptation makes merchandise appealing while keeping prices, ownership and probabilities easy to understand.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Texel density and material responsibilities](../../../../14%20Studio%20Production/Knowledge/Concepts/Texel%20density%20and%20material%20responsibilities.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
