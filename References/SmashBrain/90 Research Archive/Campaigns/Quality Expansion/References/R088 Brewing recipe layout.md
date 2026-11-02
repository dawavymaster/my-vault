---
title: Brewing recipe layout
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R088
---
# Brewing recipe layout

Reference image: **2926 × 1960 pixels**. [Original image](../Media/R088/reference.png) · [Coordinate review grid](../Media/R088/coordinate_grid.jpg). Creator/source: koda. [Source context](https://devforum.roblox.com/t/koda-general-portfolio-ui-programming/3087395). Source page/screenshot date: 2025-09-02T20:05:11.944Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Brewing recipe layout](../Media/R088/reference.png)

## Layered frame and unfinished content

The brewing reference is a 2926 by 1960 portfolio image with a dark rounded window over several offset colored sheets. A cyan outer edge, purple inner borders and magenta-blue accent shapes create a layered comic-like identity. The top toolbar contains several square slots, a long field and a red control. The main area contains wide recipe rows, with image slots at the left, text in the middle and ingredient controls at the right. Several slots are visibly empty, and one row uses a generic potion name. This is an unfinished or demonstrative layout reference, not evidence of a complete production crafting system.

The offset background sheets create depth without realistic materials. Their irregular overlap suggests printed cards or stacked panels. A soft speckled border around the composition gives it a hand-worked edge, while the central UI remains geometrically regular. This combination is relevant to the owner's comic-ish but realistic-ish direction, although the neon palette differs from Inked Steel. The useful mechanism is the separation of expressive outer decoration from disciplined inner layout. A frame can carry personality while the rows remain calm enough to read. If the decorative pattern extended behind every ingredient label, the visual identity would begin to interfere with the task.

## Recipe row anatomy

The clearest populated row places a large square image area at the left and a bold potion title beside it. Two smaller lines describe an effect and add conversational copy. At the right, ingredient names, quantity fractions and add buttons form a compact vertical list. This creates a left-to-right flow from product identity to benefits to required inputs. The structure is promising because it separates what the recipe makes from what the player must contribute. However, the right-side list is visibly constrained and partially cut off in the screenshot. A production design must ensure that a recipe with more ingredients does not hide necessary requirements behind an ambiguous crop.

The ingredient rows use purple-blue gradients and small rounded controls. Their compactness makes the panel feel efficient, but repeated add buttons can become error-prone if the labels are too close together. Each control should clearly act on its own ingredient, and the fraction should distinguish owned amount from required amount. A value such as zero out of three is easy to interpret only when the convention is consistent across the game. If the number instead means items already assigned to the recipe, the UI needs to say so. The screenshot alone cannot resolve that state model, so the research should preserve the ambiguity rather than invent behavior.

## Contrast and content quality

The potion title is bright and prominent, while the descriptive copy is much darker. That gives the title authority but risks making the actual benefit difficult to read. In a crafting interface, the effect description is not optional decoration; it helps the player decide whether spending ingredients is worthwhile. Increase contrast or simplify the wording before adding visual flourishes. The conversational line may add personality, but it should not crowd out functional information. A characterful tone is most effective when the player already understands the outcome. For SMASH Universe, item descriptions should state meaningful effects accurately and avoid vague enthusiasm that substitutes for useful detail.

The lower part of the image fades to black, obscuring additional rows. This may be a portfolio presentation device rather than an intended scroll mask. Do not automatically reproduce it as interface behavior. A slight edge fade can suggest more content, but a heavy fade can make the last visible item look disabled or unavailable. The distinction matters when a player is comparing recipes. If the production panel scrolls, use a clear scrollbar or another familiar cue, and ensure the final row can move fully into a readable region. The visual treatment should explain navigation rather than merely make a static portfolio image look dramatic.

## Adaptation to a hero game

SMASH Universe may not need a potion-brewing system, but the row anatomy transfers to upgrade requirements, quest turn-ins or cosmetic crafting if those systems are authorized. The important relationship is between outcome, benefit and cost. A hero upgrade could show the affected ability, a concise change description and the required resource. That adaptation should not invent new progression mechanics merely to use an attractive reference. Begin with an existing player task and reuse the relevant structure. The research library should make such transfers explicit so future AI work borrows a design principle rather than importing an unrelated game's economy wholesale.

In Figma, create the row as a nested component with an image slot, text group and requirement list. Allow the requirement list to grow, collapse or open a detail view according to a documented rule. Keep primary craft or confirm actions separate from ingredient inspection. Define unavailable, partially supplied, ready, processing and completed states. A recipe should not appear craftable merely because one ingredient has a bright add button. The overall readiness needs a clear summary. Test combinations where the player lacks one resource, has all resources, or has already committed some items before closing the screen.

## Motion and validation

A proposed interaction could animate an ingredient token into the recipe only after the underlying action succeeds, then update the quantity and overall readiness together. A short highlight can identify the row that changed. Avoid a long animation for every ingredient if the player must repeat the process many times. If crafting takes time, distinguish progress from resource contribution. The still shows none of these transitions, so they remain design exercises. Their purpose is to turn the attractive row structure into an understandable process, with a clear beginning, an explicit commitment and a reliable completion state.

Validate with realistic content rather than placeholder names. Include a long ingredient label, several requirements, an item with two separate effects and a recipe that becomes unavailable while the screen is open. Check text contrast at the smallest intended viewport and verify that the decorative background never overlaps the critical labels. The reference's appeal comes from layered color, rounded structure and a strong row-based composition. Its quality lesson is that expressive framing must be supported by readable benefits, unambiguous quantities and complete states. A beautiful crafting panel still fails if the player cannot tell what will be consumed or what they will receive.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
