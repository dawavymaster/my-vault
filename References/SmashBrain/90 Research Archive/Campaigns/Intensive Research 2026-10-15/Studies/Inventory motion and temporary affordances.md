---
title: "Inventory motion and temporary affordances"
tags: [research, ui, reference-study]
date: 2026-10-15
---

# Inventory motion and temporary affordances

Related: [Research index](../INDEX.md) · [Evidence ledger](../Records/session6_samples.json) · [Approved UI direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Evidence and relevance

Reference: [Dino — Roblox Inventory UI Concept](https://www.youtube.com/watch?v=Y-MSuSDVEIg). [Local video](../Media/Tutorials/Y-MSuSDVEIg.mp4), [overview](../Evidence/Y-MSuSDVEIg-s6-overview-sheet.jpg), [targeted interaction samples](../Evidence/Y-MSuSDVEIg-s6-drag-transition-sheet.jpg). Thirty-two extracted timestamps were inspected, including sixteen samples from 4.5 to 6.0 seconds. This is a portfolio concept, not verified evidence of a successful released game, player retention, accessible input support, or server-authoritative inventory handling. No audio or continuous playback was reviewed. Exact easing, response latency, and interpolation cannot be established from these samples.

The relevant lesson is a small, comprehensible change in interface state. Most of the picture remains a deliberately plain test world: a blue sky, a gray gridded ground, and a lime-colored block avatar. The interactive strip occupies a narrow area near the bottom center. This controlled background makes the card movement easy to isolate. It does not establish that the same treatment would remain readable over a crowded SMASH fight, several particle bursts, or the dark streets of Gotham. Those are separate production conditions requiring their own tests.

## What the inspected frames show

The initial strip has three pale picture cards with small numbered corners and a thin blue horizontal accent. Across the targeted samples, the cards remain aligned from approximately 4.5 through 4.8 seconds. Around 4.9 seconds, one card is visibly raised above the remaining row. The two lower cards occupy a more compact arrangement, while a red tile carrying a bin-like symbol appears to the right. The raised card remains separate through several samples, then returns to the row around 5.9–6.0 seconds. Later overview frames show a longer row and cards temporarily tilted during rearrangement.

The interpretation is an apparent drag-and-reorder interaction with a contextual discard target. The video does not expose an input event trace, so the exact press, threshold crossing, release, and inventory mutation are not verified. A red destination appearing near a moving card also does not prove that permanent deletion occurred. This distinction matters: the visible communication can be studied without inventing invisible business logic. The generic image symbols appear to be demonstration content; their presence alone is not evidence of broken production images.

The appeal comes from keeping one active item visually separate while maintaining a recognizable home for it. Vertical lift supplies a clear distinction between the item being manipulated and the items still stored. The remaining row changes position without spreading across the entire screen. A special destination appears when its meaning becomes relevant. Color therefore carries a specific local message instead of decorating every element equally. The sequence presents a small cause-and-effect story: select an object, move it away from its resting arrangement, expose a possible destination, then resolve the interaction.

## Transfer to SMASH without changing approved combat UI

SMASH already has an approved ability-card language and fixed control associations. Do not make combat abilities reorder themselves because this inventory example looks satisfying. A moving key-to-ability mapping would undermine learned controls. The appropriate application is an explicitly opened collection, loadout-editing, or cosmetic arrangement view, if such an interaction is separately requested. During combat, reuse only the clarity of a lifted active state, a restrained focus accent, or a short confirmation settle that leaves the input map stable.

Preserve the Inked Steel direction: existing Theme 089 structure, charcoal surfaces, gold bevel accents, readable condensed titles, approved rarity colors, and the current softer directional shadow. The reference's pale cards and bright blue strip are not replacement art direction. A SMASH adaptation could raise a selected cosmetic card slightly inside its existing layout, increase its local contrast, and reveal a labeled action near the selection. The action must say what it does. An icon alone should not be the only distinction between unequipping, removing a slot assignment, and permanently deleting an owned item.

## Proposed interaction specification

Describe each state before animating it: resting, focused, pressed, dragging, valid destination, invalid destination, committed, and cancelled. These are proposed design states, not states reverse-engineered from the clip. Store the original slot and item identity when manipulation begins. Keep the visual drag proxy separate from authoritative inventory state. A failed drop should return to the known origin; cancellation should restore the same arrangement; a delayed server response should not leave two apparently owned copies. Do not let an interrupted tween decide whether an item exists.

For a future prototype, begin with a small lift and a short settling movement rather than exaggerated spring oscillation. Measure whether the player can still identify the original slot at the maximum displacement. The final location should become stable before an adjacent item receives another interaction. If the pointer changes direction rapidly, the item should follow the current intention rather than finishing an obsolete decorative path. Reduce overshoot when it would cross a neighboring button or obscure a key label. These choices need user testing; the source does not provide a universally correct duration.

Roblox documents UIDragDetector as a way to add draggable behavior to a GuiObject across supported inputs. That provides an interaction mechanism, not automatic inventory validation, deletion policy, persistence, or accessible confirmation. Verify the current project input architecture before adopting it. [Official drag-detector documentation](https://create.roblox.com/docs/ui/ui-drag-detectors).

## Figma and production handoff

Create the editing interaction in Figma only when implementation is authorized. Keep the existing component dimensions and typography as the starting point. Lay out the rest state, lifted state, visible destination, cancelled state, and committed state side by side. Include the maximum length item name and a narrow mobile frame. The handoff must identify which layers move, which remain fixed, and which are only temporary visual feedback. Do not export an entire card as a single image if text, selection, and ownership indicators must update independently.

Figma variants can organize related component states through named properties and values. Use a small meaningful state set rather than generating every theoretical combination of rarity, size, ownership, hover, damage, selection, and input method. The official documentation warns that very large component sets affect file performance. [Figma component variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants). The proposed SMASH state names and workflow above are original design guidance, not claims about the reference's internal Figma file.

## Questions that reveal real quality

Can a player cancel after starting a drag without losing their place? Is the original slot understandable when several cards move? Does a controller user receive an equivalent selection-and-destination flow without needing a mouse? Can touch movement be distinguished from scrolling? Does the interface survive an item being removed by another legitimate game action while it is selected? Does a slow response display pending state without pretending the operation succeeded? Test these cases together in a small sandbox rather than polishing a single happy-path animation repeatedly.

An appropriate acceptance capture would show the same operation with pointer, touch, and controller, with long labels and an intentionally delayed response. It should also show a rapid open-close-open interruption and a cancellation over an invalid area. Record the actual result and any unresolved behavior. Nothing in this research demonstrates those cases passing. The clip supplies a useful visual principle—temporary emphasis tied to a meaningful interaction—while SMASH production quality depends on stable controls, truthful state, and legible recovery.
