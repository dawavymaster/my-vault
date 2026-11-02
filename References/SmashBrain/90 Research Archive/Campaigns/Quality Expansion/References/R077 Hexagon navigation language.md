---
title: Hexagon navigation language
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R077
---
# Hexagon navigation language

Reference image: **1080 × 252 pixels**. [Original image](../Media/R077/reference.webp) · [Coordinate review grid](../Media/R077/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Hexagon navigation language](../Media/R077/reference.webp)

## Composition and visible hierarchy

The navigation reference is a wide 1080 by 252 crop dominated by seven illustrated hexagonal buttons. From left to right, the ordinary buttons use yellow, magenta, orange, red, blue and purple, while the central play control is larger and green. Its raised position and increased size create a strong center of gravity. A small extra control sits below it. The game world remains visible behind the row, including the lower portion of a character near the middle. Because the crop contains little surrounding interface, it establishes the navigation's local hierarchy but does not prove how well the row behaves beside a full HUD, chat, or mobile controls.

Every ordinary destination combines a familiar pictogram with a short uppercase label below. The basketball, energy figure, bag, cart, chart and gift have distinct silhouettes before color is considered. This matters because hue alone is an unreliable navigation system: a player should not need to remember that purple means a specific destination. The labels complete the meaning, while the repeated hexagonal container tells the player that all these objects belong to the same interaction family. The larger play button then becomes an intentional exception. Its triangular icon is unusually simple, making the most important action also the easiest symbol to recognize at reduced size.

## Material and visual rhythm

The buttons use dark outer rims, bright colored bevels and luminous interior accents. Several have an upper-left highlight and a darker lower portion, suggesting raised surfaces. The repeated lighting direction helps the row feel manufactured as a set rather than assembled from unrelated icons. Thick black outlines around the labels preserve contrast over the textured ground. These outlines are functional, but at small scales they can close up counters inside letters. A careful adaptation must inspect the actual rendered text at the target screen size, rather than assuming that enlarging the stroke always improves readability.

The visible spacing is not perfectly mechanical. The central action occupies more width, its neighboring buttons sit lower, and the small extra button creates a second vertical level. That variation gives the row personality, but it also increases the number of alignment relationships a designer must control. The apparent arc should be authored deliberately. If buttons drift because their image bounds contain different transparent padding, the result will look accidental. In Figma, compare the visible shape bounds and the interaction bounds separately. In Studio, preserve the intended baseline while giving each destination a reliable hit region that does not depend on the exact irregular outline.

## Notifications and attention

Two red exclamation badges overlap the upper-right portions of the leftmost buttons. Their warm hue, white symbol and dark border make them conspicuous even on saturated backgrounds. However, the screen does not explain what each badge means. It might indicate a claim, a new item, or a feature update. Those states should not be conflated in a production system. An actionable reward can justify a persistent badge; a newly visited destination should usually clear its new-content indicator. A badge that never resolves trains players to ignore the whole notification system, weakening genuinely useful future messages.

There is also a tension between navigation and the character. The central icon sits in front of the character's lower body, which reinforces the play action but reduces the world's visibility. In SMASH Universe's spacious lobby, the hero should still feel like the primary subject. Position navigation inside a defined safe region and test it with short and tall avatars, large weapons, and different camera distances. The screenshot is helpful precisely because it exposes that relationship. A navigation system can be visually successful in isolation and still collide with the player's preferred hero framing once the full scene is considered.

## Figma component strategy

Create a single navigation component with icon, label, accent, badge and state properties. Define default, hover, pressed, selected, disabled and controller-focused appearances. The selected state needs more than a hue shift; a small lift, stronger rim or clear underline can distinguish it without changing the destination's established color. Keep the label's baseline stable during selection so the row does not appear to jump. The play component can be larger, but it should reuse the same material and interaction language. This protects its importance without making it look like a separate product embedded in the menu.

For the approved Inked Steel direction, reinterpret the colored shells as metal medallions with dark recessed faces and restrained colored bevel rings. Keep the recognizable icon silhouettes and short labels. Do not replace every pictogram with a detailed illustration: the charm here comes partly from how quickly the images can be read. Test the icons in monochrome and at their smallest intended display size. If the bag, gift and cart become indistinguishable, simplify their internal cuts before adding more shading. A strong icon should survive the loss of its decorative highlight and still communicate its destination.

## Responsive and input behavior

At desktop width, seven large controls can fit in a single row. A narrow phone may require a different arrangement rather than uniform shrinking. Prioritize the actions relevant to the current state, reserve thumb space, and keep gameplay controls out of the same region. In a match, the owner's existing restriction on opening the main menu remains authoritative. Researching a lively navigation row does not authorize putting every lobby destination into combat. A responsive design should adapt information availability as well as geometry, preserving the player's immediate task and preventing an attractive menu from obstructing action.

Controller navigation should follow the row predictably and treat the extra control as an intentional branch. Test what happens when focus moves down from play, then left or right. Keyboard and touch users need equally clear feedback. The still does not demonstrate hit areas, focus order, transitions or sound, so those remain implementation questions. A useful prototype would record selection errors and time to reach a destination. The reference's appeal comes from bold silhouettes, coherent materials and a clear central action. Its most important lesson is that personality and usability can reinforce each other when the component family remains disciplined.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
