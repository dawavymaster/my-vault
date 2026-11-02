---
title: Gamepass comparison
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R089
---
# Gamepass comparison

Reference image: **2926 × 1960 pixels**. [Original image](../Media/R089/reference.png) · [Coordinate review grid](../Media/R089/coordinate_grid.jpg). Creator/source: koda. [Source context](https://devforum.roblox.com/t/koda-general-portfolio-ui-programming/3087395). Source page/screenshot date: 2025-09-02T20:05:11.944Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Gamepass comparison](../Media/R089/reference.png)

## Product grid and visual identity

Koda's gamepass reference uses the same 2926 by 1960 layered frame as the brewing concept, but its content is a two-column product grid. A top toolbar contains several icon buttons, a search field and a red close control. The selected cart icon has a bright blue gradient. Two named products occupy the first row, while several lower cards contain placeholder text. Each card uses a dark rounded surface, a subtle colored edge, a large white title, smaller gray copy and a price aligned toward the lower right. The board is a portfolio concept with incomplete content, so it should not be represented as a verified live shop or current pricing model.

The frame's cyan and magenta layers give the interface an energetic personality, while the product cards remain comparatively quiet. This is an effective separation of brand expression from decision content. The decorative pattern is most visible in the gaps and at the right edge, where it does not sit directly behind the main titles. A strong adaptation would preserve that hierarchy even if the palette changes. In Inked Steel, the equivalent might be restrained halftone and metal accents outside the text fields. The design does not need to abandon personality; it needs to place personality where it supports rather than competes with reading.

## Toolbar and navigation

The top bar combines icon navigation with search in a single horizontal strip. The selected shop icon is visibly different from its dark neighbors, and the large red close control occupies the far right. The icons are simple enough to read at a glance, but their meanings may still depend on prior context. A flame, tool, cart and gear can represent several different systems. Labels or accessible descriptions are important when the interface is first encountered. The source demonstrates visual consistency, not proof that every icon is universally understood. A future prototype should test whether players can predict the destination before selecting it.

Search is prominent, which may be appropriate for a large product catalog but excessive for a handful of gamepasses. The presence of a search field can create expectations about filtering, keyboard behavior and empty results. Do not add it merely because it fills the toolbar elegantly. If the catalog is small, categories or a simple list may be clearer. If search is retained, define which fields it matches and whether results update immediately. A polished interface should make its controls earn their space through actual utility. The reference is valuable for examining the relationship between a flexible component shell and the content volume it is intended to support.

## Product copy and comparison

The named products emphasize convenience: one shortens an animation and another automates an action. Their prices appear equal in the concept, making the functional difference the main comparison. The small descriptive text is low contrast, while the titles and prices are strong. That prioritization can help scanning but also reduce informed understanding of the purchase. The exact benefit should remain legible without hovering or opening another panel. Avoid vague persuasive phrases when a precise explanation would better serve the player. State what changes, where it applies and whether any limitations exist. This is especially important when two products sound similar but affect different parts of the loop.

Several lower cards contain generic placeholders. That is a normal design-stage convenience, but it limits what can be concluded from the layout. Placeholder text often has shorter words and more predictable line lengths than real product descriptions. Populate the grid with actual representative content before approving dimensions. Test a long title, a free or owned state, a discounted product only if discounts exist, and a product with a prerequisite. The card height should accommodate meaningful copy without shrinking the font until it becomes decorative. A successful grid allows comparison across real variation rather than only across perfectly matched dummy cards.

## Purchasing and state design

The price is visually integrated into each card, but the screenshot does not establish whether the entire card is clickable or whether a separate action appears later. That distinction should be made explicit in the prototype. A whole-card target can be convenient, yet it should open an informed decision state rather than silently initiating a purchase. The player needs to know which product is selected and what the next action will do. Owned products should have a clear nonpurchase state, and failed or canceled transactions should return to the same location without losing context. These are interaction requirements, not features confirmed by the static board.

For SMASH Universe, research into monetization interfaces should not become a recommendation to charge for basic clarity or responsiveness. The source can teach product comparison, consistent card anatomy and state handling without dictating the game's economy. Distinguish cosmetic products, convenience features and gameplay advantages in the product model before designing their visual treatment. An attractive card should not conceal an important difference in consequence. Good quality means that the player understands the offer and can decline or exit easily. The user asked for a stronger game, and trustworthy choices are part of that standard.

## Figma workflow and validation

Create product-card variants for available, owned, unavailable, pending and failed states. Keep the title, benefit and price in stable positions. Use typography tokens that remain readable at the target viewing distance, and reserve enough contrast for the secondary description. Build the toolbar independently so it can support a small or large catalog without forcing unnecessary controls. The frame's layered accents can be exported as decorative assets, while product names and states remain native. Define how the lower edge indicates scrolling; a heavy black fade, visible in this concept, should not make a purchasable item look disabled or hide its price.

Test a player comparing two similar products, identifying an owned item, canceling a purchase and recovering from a connection error. Repeat with controller focus and on a small phone. Verify that the selected category remains clear without relying only on its blue gradient. The reference's appeal lies in its confident color frame and calm comparison cards. Its transferable lesson is to use expressive decoration around a stable information grid, then complete the product data and interaction states before declaring the shop polished. A well-organized shell is valuable, but the final quality depends on the accuracy and clarity of the choices it contains.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Controlled comparisons and useful conclusions](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
