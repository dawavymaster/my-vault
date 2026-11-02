---
title: SCP interface discipline
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R086
---
# SCP interface discipline

Reference image: **1920 × 1080 pixels**. [Original image](../Media/R086/reference.jpeg) · [Coordinate review grid](../Media/R086/coordinate_grid.jpg). Creator/source: koda. [Source context](https://devforum.roblox.com/t/koda-general-portfolio-ui-programming/3087395). Source page/screenshot date: 2025-09-02T20:05:11.944Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![SCP interface discipline](../Media/R086/reference.jpeg)

## Monochrome composition

Koda's SCP-themed portfolio image is a 1920 by 1080 composition with an intentionally restrained monochrome palette. A dark, heavily blurred environment fills the background. The large Site-14 title sits in a clipped rectangular plaque at the upper left, followed by a short descriptive block and a longer update log. The right side contains player progression and several paired statistics arranged around large central symbols. A prominent enter instruction sits near the lower center, while a dark footer carries the setting's institutional identity. This is a creator portfolio reference; the saved still does not establish the current interface of a shipped experience or the behavior of its entry flow.

The screen's most distinctive quality is its refusal to use bright category colors. White type and icons emerge from nearly black panels, and depth comes from broad tonal separation rather than colorful gradients. The background is blurred enough that it suggests an environment without inviting inspection. This creates a controlled, secretive mood appropriate to the setting. The same treatment would not automatically suit the optimistic parts of SMASH Universe, but it is a strong reference for a mission briefing, Gotham surveillance screen or serious character dossier. The transferable mechanism is selective contrast, not the wholesale adoption of an SCP visual identity.

## Left column and reading load

The title plaque has clipped corners, while the descriptive panel below uses a darker field and compact centered copy. Beneath it, the update-log heading becomes the strongest reading cue on the left. The log contains multiple bullet lines, with some phrases emphasized. This gives the screen information density, but the amount of text is substantial for an entry moment. A player who wants to begin may ignore it entirely. The design should therefore distinguish essential entry information from optional patch notes. A polished introduction can offer a concise current highlight and a clear route to the full log without making the first interaction feel like reading a release document.

The title's large gray letters are less bright than several smaller labels elsewhere. That can support a subdued institutional mood, but it weakens the title as the dominant entry point. The designer appears to prioritize atmosphere over conventional headline contrast. For a future SMASH briefing, that tradeoff should be intentional. If the screen is a dramatic pause, a quieter title may work; if it must orient players quickly, increase the title's contrast or simplify competing information. The still provides a composition to evaluate, not proof that users understand it efficiently. Visual sophistication and immediate comprehension are related but not interchangeable goals.

## Right column and symbolic grouping

The right side uses paired horizontal stat boxes, with a skull-like symbol between the upper pairs, a currency symbol between the middle pairs and an eye-like symbol between the lower pairs. These symbols create three conceptual groups without requiring separate large headers. Thin lines and clipped corners help the boxes feel like institutional data panels. The top progression bar, avatar circle and compact rank text form a smaller identity strip. This is an effective demonstration of icon scale as hierarchy: the large central symbols group multiple values, while the smaller avatar identifies the player without becoming the visual subject of the entire screen.

Some categories are understandable only with context, and the many numeric totals compete for attention. A dashboard should not include a statistic merely because the database can provide it. Decide which values help the player understand progress, identity or the next choice. In a superhero game, a profile might prioritize current hero, mastery, recent achievement and match readiness rather than a long wall of totals. The source is useful because its paired structure makes that selection visible: each extra metric adds another line of reading and another chance for the player to miss the information that matters most at entry.

## Entry interaction and accessibility

The centered enter instruction is the only obvious next action. Its position below the two information columns helps it function as a common conclusion. However, a phrase implying that any click enters can conflict with interactive elements such as a scrollable log, avatar or statistics. The implementation must define whether these elements are actually interactive. If a player tries to scroll the log and accidentally enters the game, the visual hierarchy has promised more inspection than the interaction permits. A dedicated begin control can be clearer when the rest of the screen contains meaningful secondary actions. This is an interaction hypothesis, not behavior demonstrated by the still.

The very dark palette also needs a practical contrast review on different displays. Large white symbols remain clear, but small gray text and thin dark borders can disappear on dim screens. Atmospheric darkness should primarily affect the background and decoration, while essential labels retain reliable contrast. A controller focus indicator must be visible without introducing a large unrelated neon color. One option is a stronger white edge and a small positional marker. Touch controls need explicit hit areas even when the visual style uses thin lines. The apparent quietness should not come at the cost of making actions difficult to discover or activate.

## Figma adaptation exercise

Create a two-column briefing component with separate modules for identity, narrative summary, update information and player statistics. Use a limited grayscale token set with clearly different roles for background, panel, border, secondary text and primary text. Keep the clipped-corner geometry consistent across modules. Prototype a concise entry state and an expanded information state rather than compressing every possible detail into the first view. For SMASH Universe, replace institutional symbols with appropriate original hero or mission iconography while preserving the disciplined use of contrast. The goal is a coherent information system, not a reskin that leaves irrelevant metrics or terminology behind.

Test whether a player can identify the screen's purpose, find the main action and inspect optional information without accidentally leaving. Check the layout at a narrower aspect ratio, where the two columns may need to stack or separate into tabs. Review the image with color removed from surrounding game footage to understand how much of its appeal comes from tonal restraint alone. The reference demonstrates that a convincing interface can feel premium without gold, bloom or constant animation. Its most valuable lesson is deliberate visual silence: the dark background creates room for selected information, provided the design remains honest about what the player can do next.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
