---
title: Shop action semantics
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R083
---
# Shop action semantics

Reference image: **1556 × 873 pixels**. [Original image](../Media/R083/reference.png) · [Coordinate review grid](../Media/R083/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Shop action semantics](../Media/R083/reference.png)

## Historical shop structure

The 1556 by 873 screenshot shows the project's October 12 shop, with a broad tan-gold header, dark content area, four featured cards and a lower currency section. Three cards display character skins, while the fourth presents a purple character pack. A countdown appears at the right of the featured section header. The bottom navigation occupies a fixed-looking band and partly covers the next content row. The screenshot is useful as a historical baseline; its displayed pack distribution and other product text are not authoritative for the current game. Later owner decisions changed those values, so this reference must never become a source for restoring old shop data.

The first three cards use real Roblox character renders, which supports the owner's preference for showing the actual product. Their neutral dark backgrounds keep the silhouettes visible, but they also mute differences between the skins. The fourth card is more conspicuous because its purple field, gold edge and pack illustration form a distinct block. This creates a strong merchandising hierarchy. However, visual prominence should correspond to the player's task rather than simply to the item the designer wants noticed. An owned skin, a purchasable skin and a random pack require different information, even if their cards share structural dimensions.

## Action semantics

The three skin cards display gold equip buttons. Gold is also used elsewhere for purchase-related actions, so the same treatment can blur the distinction between using an owned item and spending currency. The label communicates the difference if read carefully, but good UI should reinforce meaning through multiple cues. An equip action can use a selected-state convention and ownership status, while a purchase action should expose a price and currency. The goal is not to assign an arbitrary new color to every verb. It is to ensure that the surface, label, icon and surrounding information agree about the consequence of pressing the control.

A skin card also needs a relationship to its base hero. The screenshot includes smaller subtype labels beneath the skin names, but a player may still need to know whether they own the required character. A future design should make that condition visible before purchase or equip. If the skin is usable only after unlocking its hero, the transaction must not leave the player surprised. The interface should distinguish ownership of the hero from ownership of the cosmetic. This is a concrete example of why high-quality gameplay presentation depends on product rules and data relationships, not only on rendering and typography.

## Pack information and trust

The pack card combines art, a name, rarity percentages and a price. That is the correct kind of information for an informed comparison, but the historical values shown here have been superseded by the owner's later approved distribution. Do not copy them into a new design. The UI should render the current reward table and identify what happens with duplicates. The small line under the row mentions additional pack rules; it is easy to overlook because it sits between two sections. Essential limitations should be placed where a player makes the decision, with concise supporting disclosure rather than relying on a distant footer.

The reset countdown creates urgency and explains why the featured selection is temporary. Its placement in the section header is efficient, but the visual design should make the time zone and reset behavior consistent with the underlying system. A countdown is not merely decorative text. It needs correct rollover, localization and handling when the screen remains open across a refresh. If a card becomes unavailable while selected, preserve the player's orientation and explain the change. Do not animate a purchase button as though it remains valid when the product data has already changed. Trustworthy state transitions are part of the perceived quality of the shop.

## Layout and responsive design

The lower currency section begins within the viewport but its products are partly hidden behind navigation. That clipping hints that more content exists, yet it also makes the screen feel unfinished. The main scroll area needs padding equal to the persistent navigation region, including shadows and focus outlines. The viewport should not simply end at the screen edge. In a small layout, consider dedicated tabs or a clearer section transition instead of requiring a player to discover a hidden lower shelf. The current screenshot establishes a layout conflict, but it does not prove the exact scrolling implementation or whether the overlap happens on all devices.

In Figma, define a reusable merchandise card with explicit owned, equipped, available, unavailable and insufficient-currency states. Keep the render area consistent, but permit a pack to use a different information layout because its contents and uncertainty differ from a specific skin. Use a shared currency component so icons, separators and amounts remain consistent. Prototype the featured refresh, a successful equip, a failed purchase and a duplicate outcome. Design the message states before applying extra materials. That makes it easier to see whether the workflow is understandable without relying on animation to conceal a confusing transition.

## Material and motion direction

For Inked Steel, add controlled depth through beveled gold, a restrained gunmetal gradient and occasional halftone in unoccupied shadow regions. Preserve the real hero renders as the main visual subject. The featured item can receive a slightly stronger frame or a subtle light sweep, but avoid perpetual motion on every product. An equip response should be short and decisive, while a pack-opening sequence may be more celebratory because it changes the player's attention state. Those are proposed behaviors. The static screenshot does not establish how the historical shop animated, and the analysis should not invent a timing specification from a single image.

Validation should include a player who owns all three skins, one who owns none, one without enough credits and one browsing on a narrow phone. Ask each to identify what costs currency, what is already owned and what happens to a duplicate. Check that the displayed odds sum correctly and match the current server-side product table. Confirm that the bottom row remains reachable and readable above navigation. The reference's strongest feature is its use of actual character products within a consistent shop shell. The main lesson is to align visual emphasis, truthful product information and action semantics before adding more surface detail.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
