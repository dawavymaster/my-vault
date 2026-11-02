---
title: Character selection
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R093
---
# Character selection

Reference image: **3840 × 2160 pixels**. [Original image](../Media/R093/reference.png) · [Coordinate review grid](../Media/R093/coordinate_grid.jpg). Creator/source: candy. [Source context](https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967). Source page/screenshot date: 2026-10-04T08:40:40.927Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Character selection](../Media/R093/reference.png)

## Actual visible evidence
The inspected image is an unpopulated four-card presentation board. Four tall dark panels sit in one horizontal row over a soft blue and gray background. Each card has clipped upper and lower corners, a thin light perimeter, a second darker interior edge, and a faint square grid. A short white trapezoid-like accent sits below each lower edge. The large surrounding canvas has rounded corners and a dashed pale border. A small creator-credit strip sits near the bottom center. There are no visible character portraits, character names, statistics, prices, ownership states, or action labels inside the cards.

The file is cataloged as a character-selection layout study because that is a plausible use of the four portrait-shaped containers, but the image alone does not establish a shipped character selection screen. It could support several kinds of card presentation. This distinction is important: a blank frame can demonstrate proportion, alignment, and edge language; it cannot demonstrate how real characters fit, how text wraps, or how a player chooses a character. The empty state is preserved rather than being filled with imagined content in the analysis.

## Composition
The four panels occupy most of the usable horizontal width. Their equal dimensions and consistent gutters establish a calm comparison rhythm. Each is much taller than it is wide, making the arrangement suitable for full-body silhouettes or vertically stacked information. The clipped corners evoke equipment readouts or competitive character cards. The faint grid gives the empty interior a technical texture and prevents it from appearing completely flat. Because every card has the same contrast and border treatment, none currently reads as selected, recommended, locked, or more important than the others.

The background is intentionally soft and low detail. Its pale upper region and darker lower region frame the cards without introducing a competing narrative. The white lower accents could become selection indicators, but in this still they are identical beneath all four cards. Treating them as an active-state cue would therefore be an invention. The creator-credit bar and dashed outer border belong to portfolio presentation. They should not be imported into a gameplay interface merely because they appear in the saved raster.

## Critical value
Not every useful reference is a finished success. This board is a clear example of the difference between visual polish and information design. Its spacing, repetition, and beveled edge treatment are tidy. Yet the difficult work begins when content is introduced. A narrow humanoid, a wide armored body, a flowing cape, and a tall weapon create different portrait needs. A title that fits on one line can be followed by another that needs two. A locked state can reduce contrast until an already dark silhouette disappears. The reference makes these missing tests easy to identify.

For SMASH Universe, use the frame treatment as a possible comparison pattern, not as proof of a complete hero screen. A four-card layout might suit a small choice among loadout slots, featured heroes, or end-of-match awards. It is less suitable as the only access point to a roster of 141 characters. The navigation and filtering burden would be excessive if every character required paging through groups of four. The actual task determines whether the large portrait cards help or merely consume screen area.

## Content stress tests
Populate a prototype with four deliberately different cases. Use a broad character whose shoulders nearly touch the frame, a slim character with long limbs, a hero with a large cape, and a character whose identity depends on a held object. Test a long display name, a short name, a two-line subtitle, and an unavailable state. Give each card enough visual information to be identified without relying solely on a tiny caption. Do not crop away the signature weapon or face simply to force all subjects into the same bounding rectangle.

Decide whether portrait scale represents consistent camera distance or consistent perceived importance. Those are different goals. A fixed camera can make a tiny character look insignificant, while normalizing every body to the same height can erase meaningful size differences. An art-direction rule should state which dimensions are preserved and which are adjusted. Record the crop and camera rule in the component documentation. Use actual game models, following the owner's preference for real Roblox character renders rather than generated substitute artwork.

## Selection and motion proposals
A selected state could brighten one perimeter, lift its lower accent, and reveal a concise action label. Keep the other three cards stable so the player perceives a change of focus instead of a rearranged page. A small portrait movement might add life, but the frame itself should not bounce so far that the pointer target moves. On controller, left and right movement should select adjacent cards with no ambiguity. On touch, the entire portrait region can select, while the consequential action remains clearly labeled and separate.

If the board is used for rewards, staggered reveals should not prevent the user from reading an already revealed item. If used for character selection, the final confirmation must be distinct from previewing. An animation should not imply ownership of a locked character. Reduced-motion behavior can replace camera or card movement with a color and outline change. These are proposed production behaviors, not observations from the source. The static raster provides no timing, easing, sound, or input evidence.

## Construction and acceptance
Construct one card component with an interior content frame, a portrait layer, a title region, a status region, and a decorative border. Keep the clipped geometry independent of text measurement. Define minimum readable widths before deciding whether the row should become two columns or a horizontal scroller on smaller displays. Test the selected state at the same size as the unselected state. Avoid exporting the entire four-card board as one image, because text, focus, and content changes need independent control.

The acceptance test is whether real content remains legible and actionable without disturbing the clean rhythm that makes the empty board attractive. Check portrait identity at normal viewing size, name wrapping, lock-condition clarity, controller focus, and small-screen behavior. Keep this reference labeled as a frame study until those tests exist. Its strongest lesson is that polished containers are a starting point for a system, and the system is only demonstrated when real content, states, and input paths survive inside them. Compare the populated prototype against this empty source at matching size to identify which visual strengths survived the added information.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Character identity and version boundaries](../../../../14%20Studio%20Production/Knowledge/Concepts/Character%20identity%20and%20version%20boundaries.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
