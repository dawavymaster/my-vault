---
title: Anime unit inventory
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R087
---
# Anime unit inventory

Reference image: **5428 × 3032 pixels**. [Original image](../Media/R087/reference.png) · [Coordinate review grid](../Media/R087/coordinate_grid.jpg). Creator/source: koda. [Source context](https://devforum.roblox.com/t/koda-general-portfolio-ui-programming/3087395). Source page/screenshot date: 2025-09-02T20:05:11.944Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Anime unit inventory](../Media/R087/reference.png)

## Portfolio board and evidence limits

Koda's 5428 by 3032 portfolio board presents a high-contrast anime interface on a black background. A large empty units panel dominates the right side, outlined in bright cyan with a slanted title tab. On the left are two large currency readouts and three circular navigation icons. Along the panel's lower edge are equip-best and unequip-all controls, plus compact capacity indicators. Two broad roll-related actions sit below. The board contains substantial empty areas and is best treated as a component and layout concept, not evidence of a finished populated inventory. No unit artwork, sorting behavior or live interaction is established by this still.

The cyan frame is deliberately thin compared with the title tab and currency numerals. This makes the panel boundary visible without turning its entire surface into a bright object. The slanted top label and angled lower actions create a shared directional language. The black interior provides extreme contrast for future unit cards, but in the current image it also makes the composition feel incomplete. That incompleteness is useful to analyze: an empty container can demonstrate a strong frame while revealing little about whether real content will fit. Production quality cannot be judged solely from a border system that has not yet been stressed by actual inventory data.

## Currency and navigation language

The two left-side values use yellow-orange and magenta, each enclosed by an angled outlined box. Their repeated numerical format makes them peers, while hue distinguishes the resources. Without accompanying icons or explicit resource labels, a new player may not know which quantity belongs to which currency. In the intended game, familiarity might solve that problem, but a transferable design should not assume it. For SMASH Universe, pair the approved credit icon with its value and distinguish any secondary resource through both icon and wording. Color can reinforce recognition after the player learns the system; it should not be the only available explanation.

The three circular navigation buttons combine white icons and short labels. Their rings use different colors, but the icons remain the stronger semantic cue. This is a quieter alternative to the owner's large hexagonal medallions. It may be useful for secondary tools inside a larger screen, while replacing the approved main navigation would be a separate creative decision. The source shows that a component family can feel energetic through accent color and outline alone. The dark surface lets the icon remain readable, though the narrow rings may lose prominence at small sizes or against a similarly bright game background.

## Inventory actions and risk

Equip best and unequip all appear side by side at the lower-left boundary of the units panel. Their proximity is efficient, but their consequences differ sharply. One is an optimization action; the other removes the current loadout. Their colors provide some distinction, yet both are compact outlined controls. A production design should account for accidental activation, particularly on touch. The player should understand whether equip best changes only empty slots, replaces every unit or follows a particular scoring rule. A vague convenience action can undermine trust if it silently changes a carefully constructed loadout. The reference's compactness therefore needs to be balanced with clear consequences and recoverability.

The lower-right capacity indicators combine icons, fractions and small plus controls. This is space-efficient, but it mixes information with a potential upgrade or purchase action. A plus symbol can mean add, expand, buy or inspect. The intended consequence should be explicit when selected. The two fractions also represent different limits, so their icons must be distinguishable at gameplay scale. Do not copy the numbers as a product recommendation. Instead, use the board to study how capacity information can remain close to the inventory it constrains, while keeping any monetized expansion separate from an ordinary add-to-loadout operation.

## Populated-state design exercise

Populate the large empty panel with representative content before judging its spacing. Include a few visually similar units, a very long name, several rarity levels, locked entries and duplicate copies. Test whether the cyan outline still helps when the interior contains many bright cards. The frame's unusual slant may reduce usable space near the edges, so align the actual grid to an intentional inner rectangle rather than letting cards approach the angled border arbitrarily. Define padding from visible content bounds, not only from transparent image bounds. A convincing frame becomes a useful interface only when content maintains a consistent rhythm inside it.

Add sorting, filtering and selection details only when they solve a specific roster task. A search field may be essential for 141 characters, while a small collection could use category tabs. The interface should show how many results remain and what to do when no results match. An empty state should explain whether the player owns no units or merely has a restrictive filter active. These are different situations and require different actions. The source's current empty panel is a useful prompt for this distinction, but it must not be described as a deliberately designed empty-state experience unless the creator documents that intent.

## Figma and Roblox translation

In Figma, separate the decorative slanted frame from the internal layout container. Use components for navigation, resource readouts, loadout controls and capacity indicators. Keep the black negative space as a deliberate background token rather than baking it into every asset. Define states for selected units, pending equip actions and unavailable capacity. The broad roll and auto actions below should be related clearly to the inventory workflow; if they initiate a different activity, they may belong in a separate screen. In SMASH Universe, no new roll mechanic should be inferred from this reference. Study its hierarchy while preserving the game's actual progression design.

The final evaluation should ask whether the interface remains understandable when it is no longer empty. Test a full inventory on a phone, controller navigation across the angled panel and a player trying to undo an automatic loadout change. Verify that the currency readouts have clear meanings and that plus controls do not conceal costs. The board's appeal comes from sharp contrast, confident accents and simple geometric rhythm. Its limitation is equally instructive: a polished component shell is only the beginning. Real content, state coverage and consequence clarity determine whether that visual language becomes a dependable game interface.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
