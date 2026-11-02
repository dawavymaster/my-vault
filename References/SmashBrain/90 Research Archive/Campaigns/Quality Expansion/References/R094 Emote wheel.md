---
title: Emote wheel
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R094
---
# Emote wheel

Reference image: **3840 × 2160 pixels**. [Original image](../Media/R094/reference.png) · [Coordinate review grid](../Media/R094/coordinate_grid.jpg). Creator/source: candy. [Source context](https://devforum.roblox.com/t/ui-portfolio-mrcandydevs-ui-design-portfolio-updated-2026/3435967). Source page/screenshot date: 2026-10-04T08:40:40.927Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Emote wheel](../Media/R094/reference.png)

## Visible structure
The emote interface divides the screen into a large radial selector on the left and a rectangular library on the right. Eight wedge-shaped slots form a ring around a broad empty center. Each wedge contains a gray block-character placeholder and the label Emote Name. The upper-left wedge is bright cyan, while the other wedges remain dark charcoal. Thick gaps separate the segments, making each direction distinct. A narrow vertical stack of rounded page markers sits farther left between triangular up and down arrows, with a visible 1/4 page indicator nearby.

The right library has a top row containing Filter, Sort By Date, and Sort By Name controls. Beneath it is a search field with a magnifying-glass symbol and a small sorting or filtering icon at the far right. Six emote cards appear in two columns and three rows. Each repeats the gray avatar, a placeholder name, and a small outlined heart. Bottom arrows flank page number 1. The background is a restrained blue-gray gradient, with a dashed pale outer border and a creator-credit strip near the lower right.

## Why the arrangement is useful
The radial layout expresses quick access through direction. The library expresses browsing through rows, search, and sorting. Separating those tasks is the strongest idea in the reference: the player can maintain a small set of immediately available emotes while a larger collection remains searchable. The large empty center creates breathing room and could preserve a view of the character, but no character preview is present there in this still. The bright cyan wedge provides an unmistakable current focus without requiring every item to be equally vivid.

The duplicated placeholder art limits what can be concluded about discoverability. A real emote library contains motions that may look identical in a neutral pose. A still thumbnail needs a recognizable key pose, a clear name, or a short preview. Eight identical gray avatars cannot demonstrate whether the intended emotes are distinguishable. The reference therefore supports the architecture of the interaction more strongly than its content design. The small hearts suggest favoriting, but the still does not show a filled favorite state or explain whether favorites affect the wheel.

## Radial interaction decisions
A production wheel needs a precise selection policy. For mouse input, define whether the pointer selects by angle from the wheel center and whether distance matters. Provide a dead zone near the center so an uncertain movement does not activate an unintended segment. For a controller stick, the directional mapping should remain stable and account for diagonals. Releasing the open-wheel button could confirm, or a separate button could confirm; choose one consistent behavior and show the hint. Do not combine both unpredictably.

Touch requires care because a finger can cover the selected slot. A press-and-drag wheel can work, but it needs a visible focused label away from the finger and a reliable cancel zone. If the wheel is too large for a smaller screen, reduce the number of simultaneous slots or use a different layout rather than shrinking every target. The page markers must have a clear relationship to the wheel. In the still, the visible marker stack and 1/4 text do not by themselves explain how many loadout pages exist or which marker corresponds to the current page.

## Library and assignment behavior
Browsing an emote and assigning it to a slot should be distinct operations. A useful flow is to select a library item, preview its animation, then choose an empty or replaceable wheel slot. Show the resulting assignment immediately and allow it to be reversed. If dragging is supported, provide an equivalent button-based route for controller and touch accessibility. A favorite heart should not silently equip an emote. Sorting should preserve the selected item whenever practical, and search should give a useful empty result instead of a blank rectangle.

The two sort buttons can be interpreted in several ways. They might be alternatives, independent toggles, or buttons that open menus. A finished design should communicate the active sort field and direction. Filter needs to reveal which restrictions are active, especially when the player thinks an owned emote has disappeared. A clear reset action can prevent that confusion. Pagination and filtering should work together; a filter that reduces the result count must not leave the user stranded on an empty later page.

## Animation presentation
An emote preview is itself an animation-quality test. Start from a consistent neutral pose, show the defining action, and return cleanly or loop without a visible discontinuity. Avoid a thumbnail animation that begins halfway through a gesture, since that can make different emotes look alike. Keep preview camera framing consistent while accommodating tall jumps, floor moves, and wide arm poses. The library should not run every full-detail preview simultaneously if that harms performance. A selected-item preview can communicate more while spending less rendering work.

For SMASH Universe, use project character rigs and verified emote clips. Preserve each character's proportions rather than forcing a generic gray avatar into every preview. A heavy armored character and a small agile character may require different motion clearance even when sharing an emote. Test weapon and cape visibility during previews. If equipment is hidden for readability, make that a documented preview rule rather than an accidental mismatch with gameplay. The reference has no evidence of these rig or performance decisions.

## Visual adaptation and acceptance
In Figma, model wheel slot, library card, favorite state, filter chip, and page selector as separate components. Use the established charcoal and gold language instead of adopting cyan as a new global accent. Keep active focus distinct from equipped assignment and favorite status. Test the wheel against a bright sky, dark room, and busy combat scene. The selected wedge must remain obvious without relying only on hue. Text should not rotate into awkward reading angles merely to follow the circle.

Validate by asking a player to assign an emote, switch wheel pages, favorite another, find it through search, and cancel an accidental selection. Test a missing animation, a locked emote, a long name, and a controller-only route. Record whether the player can predict which emote will play before releasing the control. This reference is valuable for pairing a fast radial launcher with a structured library. Its unresolved assignment flow and placeholder previews identify the work necessary to turn an appealing arrangement into dependable interaction.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)
- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
