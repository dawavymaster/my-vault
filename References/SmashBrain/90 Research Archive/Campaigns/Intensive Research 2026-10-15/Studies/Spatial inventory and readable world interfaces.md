---
title: "Spatial inventory and readable world interfaces"
tags: [research, ui, reference-study]
date: 2026-10-15
---

# Spatial inventory and readable world interfaces

Related: [Research index](../INDEX.md) · [Evidence ledger](../Records/session6_samples.json) · [Approved UI direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Evidence and review limits

Reference: [BuiltToWreck — Sci-fi Spatial Inventory](https://www.youtube.com/watch?v=Qsmts8kjgA8). [Local video](../Media/Tutorials/Qsmts8kjgA8.mp4), [overview](../Evidence/Qsmts8kjgA8-s6-overview-sheet.jpg), [opening samples](../Evidence/Qsmts8kjgA8-s6-inventory-opening-sheet.jpg). Thirty-two timestamped stills were inspected, with a focused interval from 1.1 to 2.1 seconds. The larger individual frame at approximately 1.89 seconds was inspected for text hierarchy and panel placement. This is a short interface showcase. Its presentation does not establish the exact GUI class, input implementation, network behavior, accessibility support, or measured runtime cost.

The environment is dark and textured: uneven rocky surfaces, tall grass, and a red-and-black block character wearing a hat with branching shapes. A gray translucent inventory panel occupies the right side beside the avatar. Its angled headers and uneven outer silhouette suggest a technical display that belongs in the scene. The character remains visible on the left, giving the menu a physical context. The useful question is how a detailed interface can feel connected to a character while retaining the clarity expected from an ordinary menu.

## Visible composition and changes

In early targeted frames the inventory is absent. Around 1.3 seconds, the panel is already visible farther to the right; subsequent samples move it closer to its settled placement beside the character. By the later samples, a large storage grid forms the left portion of the panel, with a vertical resource column on the right and a lower description-and-actions region. The title sits above these areas on a broad angled tab. The avatar's arm is raised near the display. Later overview samples show a pickaxe in hand, the panel closed, and then the panel open again.

The resource column uses separate categories, a repeated icon-and-quantity arrangement, and neutral gray containers. Zero quantities recur. The grid has much more empty space than occupied content. The lower region provides contextual instructions associated with the selected or hovered object. This hierarchy separates three questions: what is in the bag, how many resources exist, and what can be done with the current object. The generous empty grid helps the occupied cell stand out. It also means this short demonstration does not prove the layout handles a fully populated inventory.

A crucial limitation is that apparent perspective does not identify the rendering method. The panel might be world-mounted UI, projected UI, or a screen composition designed to look spatial. Do not label it a SurfaceGui implementation without inspecting code. Roblox supports both screen interfaces and interfaces attached to objects, but the correct choice depends on the task. [Roblox UI overview](https://create.roblox.com/docs/ui). This study treats spatial placement as a visual result and keeps implementation choices open.

## Why the result feels integrated

The panel occupies a believable conversational space beside the avatar rather than covering the character's face. The raised arm and open display create a coordinated pose. The scene remains visible through the panel, which reduces the abrupt separation between play and inventory inspection. Repeated angled tabs give the interface a consistent visual grammar. A broad title establishes the panel before the smaller cells and quantities ask for attention. These are observations about composition; they are not proof that every label is comfortably readable at normal device size.

Transparency introduces a real design tradeoff. Grass, rock, and lighting detail remain behind the text, so local contrast can change with the camera. The small instructional text is much less prominent than the large heading. A SMASH adaptation should preserve character presence while placing important labels on sufficiently stable surfaces. A solid or nearly solid backing behind text can coexist with translucent borders and decorative gaps. A cinematic interface should not force a player to search for a favorable background before understanding how to leave it.

## Appropriate SMASH use

This treatment could inform an optional character inspection scene, a technology-themed equipment preview, or a contextual terminal. It should not automatically replace the approved combat HUD. Health, ultimate charge, ability availability, and key bindings must remain consistently located and rapidly readable during a fight. A spatial panel that drifts with a character is a poor default for information that must be read while the camera tracks an opponent. The strongest transfer is a themed inspection presentation with a clear exit and a predictable relation to the character.

Preserve the Inked Steel foundation in any future Figma exploration. Carry over the existing panel silhouette, approved color semantics, condensed titles, and controlled halftone usage. Use character-specific lighting or a subtle technology motif as secondary treatment. For Cyborg, a diagnostic display can describe an existing ability without turning all menus neon green or adding a different control scheme. For Batman, a restrained equipment inspection could use a dark technical overlay without implying that the game now supports attachment crafting. Theme should clarify the selected character, not expand gameplay scope by accident.

## Proposed layout and animation rules

Establish a stable reading rectangle inside the dramatic outer shape. Keep the title, main information, primary action, and close control inside that rectangle at every supported aspect ratio. The character can move within a separately bounded presentation area. If the camera angle changes, constrain the interface's screen-space distortion so text does not compress into a narrow trapezoid. Decide whether the panel intentionally tracks the character or the screen, then implement one coherent relationship. A mix of partially tracked elements is likely to look detached when the camera turns.

The opening should communicate availability before decoration finishes. A short panel reveal may be useful, but the exit control must become usable promptly. If the user closes during entry, reverse or cancel from the current state instead of waiting for the full reveal. If the character dies, respawns, or the underlying model disappears, the menu must release input focus and restore the correct camera state. These are original implementation requirements for a future prototype; none has been tested in this research session.

Roblox provides size constraints, aspect-ratio constraints, and automatic sizing tools. A scrolling inventory's content sizing needs to be handled separately from its visible frame dimensions. These mechanisms help implement a resilient layout, but they do not select a good hierarchy for the designer. [Official UI size modifiers](https://create.roblox.com/docs/ui/size-modifiers). Begin with the intended reading order, then use constraints to preserve it instead of shrinking every element until it fits.

## Verification exercise

Build a future review scene with a bright background, a dark background, a busy particle burst, and a narrow viewport. Compare the same text and icon arrangement under all four conditions. Fill every grid cell, use the longest supported name, show a zero resource count and a large count, and move focus between the first and last items. Verify that the selected item has an identifier beyond color. Touch and controller users need equivalent actions even if they never hover over a cell.

Evaluate the design at actual display size, not only on a large Figma canvas. Record whether the player can identify the selected item, read its consequence, activate the intended action, and exit without searching. If spatial treatment prevents any of those tasks, reduce perspective or background transparency before adding brighter glow. The reference's main value is the relationship between character pose, panel placement, and information grouping. Its brief polished presentation is a starting point for testing, not evidence that the full production problem has already been solved.
