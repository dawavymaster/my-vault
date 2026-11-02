---
title: "Responsive combat HUD across input and screen changes"
tags: [research, deep-archive, ui, input, cross-platform]
date: 2026-10-14
status: research-and-proposed-exercises
implementation: false
---
# Responsive combat HUD across input and screen changes

## Evidence reviewed

The automatic-caption passage at 09:05–11:50 of [Reach Every Player, RDC 2025](https://www.youtube.com/watch?v=R1gecdxghwE) discusses building responsive behavior into individual UI elements and their containing layout. Current Roblox [input documentation](https://create.roblox.com/docs/input) describes action-based bindings and preferred-input detection. Its [ScreenInsets reference](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets) distinguishes device and core-UI safe areas, recommending unobscured areas for important controls. These are current documentation findings, not a live audit of SMASH's HUD or proof that an older tutorial uses the same APIs.

The design problem is broader than shrinking a desktop interface. A player on touch needs space for movement and camera gestures; a controller user needs a visible focus path; a keyboard user expects concise prompts that reflect bindings. A handheld device may change between those modes without changing its screen. Design the ability interface around actions and information hierarchy, then let the presentation respond to the active input. A single fixed row of keyboard letters is not a complete cross-platform design even if it remains visible at every resolution.

## Proposed layout matrix

Start with three information levels: immediate combat decisions, short-term status, and secondary context. Health, the selected target cue, and ability availability may require persistent visibility, while detailed descriptions can wait for a menu or inspection state. The exact hierarchy should be tested with the game's combat rules. Place the most urgent information where it can be noticed without blocking the opponent's body. A corner that looks empty in a static screenshot may be occupied by a thumb, a system control, or an incoming attack during play.

Build a small matrix covering narrow and wide displays, touch and controller input, and short and long localized labels. The goal is not to invent dozens of custom layouts. It is to expose which relationships should remain stable: consistent spacing inside a tile, a recognizable grouping of abilities, and a clear separation between controls and subtitles. When a row no longer fits, decide whether it wraps, compresses within limits, or switches arrangement. Letting every element scale independently can preserve proportions while destroying the hierarchy of the group.

Focus navigation is a motion-design problem as well as an input problem. The selected item should be unmistakable, and the next directional move should lead somewhere predictable. A focus highlight can animate quickly between items, but the underlying selection must not lag behind it. Test moving from the hero roster to an ability description and back, including a disabled item and an empty slot. The focus should never disappear into a decorative element or remain on an item that has been removed. A strong mouse-hover treatment alone does not solve this case.

## Screen changes during combat

Treat input changes as ordinary events. A player may touch the screen after using a controller, reconnect a device, or open a menu that changes the active interaction model. Update prompts without rebuilding unrelated HUD state or interrupting the current cooldown display. If controls move, preserve the player's understanding of which action they represent. A sudden relocation of the ultimate button while it is being aimed could be more harmful than a brief delay in a decorative transition. Test the change during an active ability, not only from the main menu.

Subtitles need their own reserved space and timing review. A dramatic camera angle may place a character's face or feet near the bottom of the frame, so the subtitle band cannot be treated as harmless empty space. Check two-line dialogue, speaker labels, and simultaneous combat notifications. If text size increases, the layout should preserve the essential action rather than cover it. Color can reinforce status, but shape, wording, and motion should carry enough meaning that a player does not depend on distinguishing two similar hues under bright VFX.

The proposed acceptance session uses the same short fight and menu route across the matrix. Record missed taps, uncertain focus, clipped labels, and moments where a prompt contradicts the active device. This is an unexecuted research exercise; no claim of mobile or controller testing is made. The result should be a prioritized defect list tied to a concrete state and screen condition. That makes responsive design part of combat quality, with a stable interface that helps players act quickly rather than a collection of screenshots that happen to fit inside different rectangles.

Related: [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Media candidate records](../Records/animation_media_candidates.json).

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md) — What action or condition does this visual state actually represent?
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md) — Does the same action stay understandable when the device changes?
- [Controlled comparisons and useful conclusions](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md) — What changed and what evidence says it helped?
<!-- /knowledge:concepts -->
