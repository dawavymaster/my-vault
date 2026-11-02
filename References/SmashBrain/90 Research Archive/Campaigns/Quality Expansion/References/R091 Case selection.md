---
title: Case selection
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R091
---
# Case selection

Reference image: **2560 × 1440 pixels**. [Original image](../Media/R091/reference.png) · [Coordinate review grid](../Media/R091/coordinate_grid.jpg). Creator/source: candy. [Source context](https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967). Source page/screenshot date: 2026-10-04T08:40:40.927Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Case selection](../Media/R091/reference.png)

## Visible composition
The case page uses three equal merchandise columns on a nearly black violet field with a faint square grid. White corner brackets give each column the feeling of a technical display rather than a rounded toy card. A gold case occupies the upper section of each column. Its beveled lid, reinforced corners, bright top planes, darker side plane, and pistol silhouette establish the reward category before the orange PISTOL CASE title is read. Eight small weapon cells form two rows beneath each title. Each cell repeats a COMMON caption and a compact side view of a pistol. The bottom row of each large column offers two prices separated by a small OR indicator.

The top navigation contains CURRENCY, CASES, GAMEPASS, and DAILY SHOP, followed by a red close symbol. In this still, GAMEPASS has the conspicuously light selected background while the content heading says BUY CASES. That discrepancy is visible and should be treated as an unresolved state in the concept. A narrow band above the products displays shared rarity odds. The displayed sequence is common 45%, uncommon 28%, rare 15%, epic 8%, legendary 3%, and mythic 1%. Those values total 100 in this particular mockup; they are not SMASH Universe economy requirements.

## Appeal and limitations
The gold case is the largest bright object in each product region, so the eye finds what is being opened before inspecting its possible contents. Repeated positions let a player compare alternatives without relearning the page. The thumbnail grids communicate quantity more quickly than a paragraph. Thin dividers and generous black interiors keep the many small rectangles from merging into a solid bright mass. The background grid contributes a workshop association while remaining dim enough to avoid competing with weapon silhouettes.

The design also demonstrates a weakness of perfect repetition. All three products show the same title, case image, count, prices, and repeated small pistols. There is no meaningful purchase distinction in the inspected still. A finished shop would need actual category differences, ownership indicators, or reward previews. Repetition is useful as a layout stress test, but it cannot establish whether real merchandise is easy to compare. The creator watermark overlaps part of the right column; that is portfolio presentation, not an element to import into the game.

## Translating the hierarchy
For a SMASH case comparison, preserve the sequence of product identity, eligible rewards, price, and action. Replace generic pistol thumbnails with verified game renders or owned reward icons. Keep character portraits large enough to distinguish costumes that share a silhouette. If the card only has room for four legible rewards, show four plus a clearly labeled complete-list action rather than squeezing twenty portraits into decorative dots. The visible content must describe the actual reward pool supplied by the game data.

A shared odds strip is appropriate only when the displayed products truly share a distribution. Different distributions require product-specific disclosure. Separate the probability of a rarity from the probability of a particular item. Avoid presenting one as the other through an ambiguous heading. Dates, temporary pools, and ownership rules should remain adjacent to the relevant choice. These are content requirements to verify against the current implementation; the mockup itself provides no evidence about purchase processing, inventory delivery, or duplicate handling.

## Proposed interaction
Make each payment path identify its currency in text as well as through its icon and color. The pictured yellow and green amounts can be scanned quickly, but equal numerical prices do not imply equal value. On selection, show the chosen item and payment type before any consequential action. Disable a pending purchase consistently and return a clear result. A purchase that adds a case to inventory should say that it has added a case, rather than immediately implying that a reward was revealed. The footer already describes this distinction in small text; the result state should reinforce it.

On controller, give the selected purchase button a strong border and an accessible label without shifting neighboring cards. A horizontal merchandise list needs predictable left and right navigation. On touch, odds and help affordances need room independent of the purchase hit area. Closing the menu should not accidentally activate a nearby payment control. A keyboard focus path should visit the category tabs, the selected product, its details, and its payment actions in a logical order. None of these behaviors can be confirmed from the static source.

## Figma construction
Build the product column as a component with content slots for the case render, category title, reward count, reward grid, and purchase row. Use consistent internal padding rather than independently positioning repeated elements. Define selected, unavailable, owned, pending, and error variants around the same frame. Keep the corner bracket treatment as a reusable decorative layer, not four unrelated shapes that drift when the card resizes. Test long translated names and large quantities in the same components before exporting anything.

The project can adopt the mechanical confidence of this composition while retaining Inked Steel charcoal and gold. Do not adopt the source rarity palette automatically; use the established project rarity mapping. A subtle case light sweep could focus attention when a product first enters view, but repeated full-screen flashes would undermine comparison. The valuable animation would be a short, readable state change at the selected card, followed by stillness while the user reads. That proposal is a design direction, not observed motion in this reference.

## Validation
A useful prototype test asks a new player to identify which case contains a desired reward, explain the payment currency, and find the complete reward pool. Record wrong selections and hesitation rather than merely asking whether the screen looks good. Then test insufficient funds, an already owned reward, a loading thumbnail, a rejected transaction, and a narrow display. Verify that the selected tab actually matches the content. The reference earns a place in the library for its strong product hierarchy and compact comparison structure, while its repeated placeholder content and mismatched selected tab remain explicit cautions. It is a visual concept, not evidence that the underlying store flow works.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
