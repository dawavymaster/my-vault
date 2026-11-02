---
title: Daily shop merchandise
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R090
---
# Daily shop merchandise

Reference image: **2560 × 1440 pixels**. [Original image](../Media/R090/reference.png) · [Coordinate review grid](../Media/R090/coordinate_grid.jpg). Creator/source: candy. [Source context](https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967). Source page/screenshot date: 2026-10-04T08:40:40.927Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Daily shop merchandise](../Media/R090/reference.png)

## Daily shop composition

MrCandyDev's 2560 by 1440 daily-shop portfolio image uses a dark violet grid background and a centered commerce panel. Four narrow tabs sit above the content, with daily shop highlighted in a light surface. A green section header contains a cart icon and a rotation countdown. The featured bundle occupies a broad purple rectangle with descriptive text at the left, three large weapon renders across the middle and a buy action at the lower right. Beneath it, four smaller item cards form a row. A narrow disclosure strip closes the panel. A creator watermark is visible outside the content area and is retained in the archived reference rather than treated as game UI.

The featured bundle establishes an unmistakable hierarchy. Its width, purple field and large renders make it the first object noticed after the header. The smaller cards below repeat a common anatomy: name, rarity, image and price. Thin corner brackets and narrow outlines produce a technical rather than toy-like style. This can be useful for a superhero equipment or cosmetic screen, provided it remains consistent with the existing game's chrome. The reference is a creator's portfolio work; the still does not establish a shipped game's current implementation, commercial results or user-testing outcome. Its quality is evaluated through visible composition and interaction implications.

## Product rendering and scale

The three featured weapons are arranged at different angles, creating a fan-like composition with varied silhouettes. The silver and gold examples receive strong highlights, while the dark weapon relies on edge contrast to remain visible. This arrangement gives the bundle a premium presentation without needing an animated background. It also creates a comparison problem: perspective and scale differ, so the player is not seeing a neutral catalog comparison. That is acceptable for a featured hero image, but a detailed inspection view should provide consistent framing. In SMASH Universe, the same distinction applies to a dramatic skin banner versus a roster card intended for accurate comparison.

The four smaller cards repeat very similar images and titles in the supplied concept. This makes the rarity-colored outlines easy to study, but it does not prove that the layout handles a diverse catalog well. A real shop may contain a cape, a full-body skin, a small accessory and a pack, each with different visual mass. The image region should be composed around the product's meaningful silhouette rather than fitted mechanically to a uniform bounding box. Test whether small items remain recognizable and whether long objects become awkwardly diagonal. The featured section can be expressive; the comparison row should remain dependable and readable.

## Color and category semantics

Green is used for the shop header, countdown, buy action and prices. Purple frames the featured bundle, while lower card outlines vary by rarity. This creates a coherent commerce identity, but the functions of color need to remain distinct. A green price should not imply affordability if it is always green, and a colored border should not be the only rarity indicator. The small rarity labels provide necessary redundancy. For SMASH Universe, use the approved rarity mapping even if an external example assigns categories differently. Research should capture how the system works, not import unfamiliar meanings that conflict with the player's existing learned vocabulary.

The rotation timer has unusually high prominence in the section header. It gives the shop a live-service rhythm, yet the exact repeated digits in the concept should be treated as demonstration content. A future implementation must use actual remaining time and handle refresh boundaries. The interface should preserve a selected item's context if the shop rotates while the player is inspecting it. If the item is no longer available, say so before allowing a transaction. Visual urgency is not a substitute for state correctness. A timer can be informative without becoming the strongest pressure element on the screen, particularly when the player is still learning the product categories.

## Bundle information and disclosure

The bundle's text area includes a short descriptor and an includes list. That is a useful structure, but repeated placeholder-like entries in the supplied image show why real content must be tested. A bundle should name its contents accurately and distinguish included items from illustrative artwork. A small gift icon appears near the upper-right corner, suggesting another possible action, but its behavior is not established. If gifting exists, it needs a separate confirmation and recipient flow. If the icon is decorative, it should not look like an actionable control. The reference provides a visual question to resolve rather than an implementation answer.

The footer contains purchase conditions and a note about cosmetic items. Such disclosures should be readable at the intended viewport and consistent with the actual product rules. They should not be used to compensate for misleading card labels. In a high-quality shop, the main card already communicates the item type, price and ownership state. The footer can provide general policy context. For SMASH Universe, keep product descriptions grounded in the actual game and do not infer new gifting, refund or cosmetic-only policies from this image. Those are owner decisions that must precede the visual implementation.

## Figma exercise and testing

Build a featured-bundle component and a compact-item component that share typography, currency presentation and state semantics. Use corner brackets as a decorative language only if they remain readable at small sizes. Keep the countdown, category tabs and product list in separate layout groups. Prototype owned, unavailable, insufficient-currency and selected states. The featured art should not cover the includes list when the viewport narrows; a stacked mobile layout may be more effective than shrinking the entire desktop composition. Record which elements can wrap, which can hide and which must remain visible for an informed purchase.

Evaluate the screen with realistic mixed products and long localized names. Ask a player to identify the featured bundle's contents, compare two rarities, determine whether they can afford an item and find the exit. Check that a controller focus outline remains distinct from the rarity border. The reference's appeal comes from a strong featured-versus-catalog hierarchy, dramatic product renders and restrained technical framing. Its deeper lesson is that a premium look becomes convincing when the visual hierarchy is matched by complete product information, accurate states and a responsive layout that preserves the player's ability to make a clear choice.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
