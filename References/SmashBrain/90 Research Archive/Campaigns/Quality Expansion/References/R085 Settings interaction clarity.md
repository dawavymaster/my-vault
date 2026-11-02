---
title: Settings interaction clarity
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R085
---
# Settings interaction clarity

Reference image: **1513 × 833 pixels**. [Original image](../Media/R085/reference.png) · [Coordinate review grid](../Media/R085/coordinate_grid.jpg). Creator/source: owner. [Source context](../../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md). Source page/screenshot date: 2026-10-10 to 2026-10-12.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Settings interaction clarity](../Media/R085/reference.png)

## Historical settings layout

The 1513 by 833 screenshot shows the project's historical settings screen within the same charcoal-and-gold shell used by other menus. Three wide rows control effect detail, reduced flashes and camera shake. Each row places its title and short description at the left and a compact state button at the right. A small controls legend sits below, while the navigation and round countdown occupy the bottom. The layout is straightforward, but the screen has a large quiet area beneath the settings and very small explanatory text relative to the overall window. This is a baseline for analysis, not a claim about the current live settings implementation.

The three settings share a stable row structure, which makes comparison easy. The labels identify the feature, and the descriptions explain its effect in ordinary language. That is stronger than presenting unexplained technical names. However, the right-side buttons use similar dark surfaces for both a multilevel choice and binary states. A player must read the word to know whether pressing cycles through quality levels, toggles a boolean, or opens a submenu. The interaction type should be visible. A segmented control, a clear switch or an explicitly labeled cycle action can make the behavior more predictable without adding decorative complexity.

## State semantics and wording

Reduced flashes is phrased as an accommodation, so an on state means that a reduction is active. Camera shake is phrased as the effect itself, so an on state means that additional motion is active. Both labels are understandable independently, but their opposite relationship to intensity can confuse rapid scanning. The design should either maintain the existing language with very clear descriptions or adopt a consistently framed set of controls. Do not silently reverse a setting's meaning during a visual redesign. Existing player preferences must map correctly, and the UI should show the resulting behavior rather than merely the stored boolean value.

Effect detail is described as affecting decorative particles and accent trails. That distinction is valuable because it implies that important gameplay information should remain visible at lower settings. A quality system should preserve telegraphs, hit confirmation and essential range indicators while reducing secondary decoration. The screenshot cannot verify that the implementation actually makes that distinction, so the research lesson is a test requirement. Compare the same ability at each setting and ensure the player receives the same actionable information. A lower visual setting that removes a warning would alter gameplay readability, not just appearance, and should not be treated as an acceptable optimization shortcut.

## Visual hierarchy and space

The gold header dominates the top, while the individual row titles are relatively small. That can make the screen feel spacious but underused. More empty space is not automatically better hierarchy; the spacing should help the player distinguish groups and understand consequences. Increase the prominence of the setting names within the approved typography system, and align descriptions to a consistent reading width. Keep the controls close enough to their labels that the relationship remains obvious on a wide monitor. A row spanning nearly the whole screen can create a long eye movement between the explanation and the state the player is about to change.

The controls legend below is dense and contains several mappings in a small area. Historical mappings may also differ from current rules, including the owner's restriction on opening the menu during a match. A polished redesign should not copy this text as a current control specification. Read the authoritative input configuration and present bindings appropriate to the active device. Keyboard, controller and touch users need different help. A compact reference can be useful, but it should not become a tiny catch-all paragraph that is technically present and practically unreadable. Consider a dedicated controls view with clear grouping and remapping support only where the game actually implements it.

## Figma component exercise

Create a settings-row component with title, description, control slot and optional status message. Use a switch component for binary choices and a segmented or list control for enumerated quality levels. Define focused, hovered, pressed, disabled and saving states. The current value should be visible before interaction and remain understandable when focus moves away. If a setting applies immediately, show the result promptly. If it requires confirmation or a restart, state that next to the control. Do not introduce a generic apply button unless the underlying behavior needs one, because it would add friction and create uncertainty about whether a change has taken effect.

A useful prototype includes a small preview area where relevant, but the preview should never become a distracting spectacle. For camera shake, a short optional demonstration can help players understand the intensity. For reduced flashes, a textual explanation may be safer and more efficient than repeatedly flashing the entire screen. These are proposed design exercises, not observed features of the reference. The project's metal and ink treatment should provide consistency with the rest of the UI while keeping the settings themselves quiet. This is a utility screen: its quality comes from control and clarity, not from competing with an ultimate cutscene for attention.

## Persistence and gameplay verification

Settings need clear persistence rules. Verify whether changes survive respawn, character switching, server travel and a later session. If a preference is device-specific, distinguish that from an account-wide setting. Avoid showing a successful saved state before persistence has actually succeeded. When a player changes effect detail during an active sequence, define whether existing particles are adjusted or only future effects use the new level. That behavior can affect perceived reliability. The screenshot provides no evidence for these cases, but a production-quality settings system must handle them consistently and avoid leaving stale effects or camera offsets behind.

Test the screen with keyboard, controller and touch input, including focus visibility against the dark rows. Check the smallest description at the intended viewing distance, confirm that controls do not collide with the bottom navigation, and verify that the round countdown has its own space. Then test the actual game behavior for each option rather than accepting a changed label as proof. The reference's appealing quality is its simplicity: only a few relevant choices, each with a short explanation. The opportunity is to make control types, semantics, typography and persistence as clear as the basic layout, producing a settings screen that gives players dependable control over presentation.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)
- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)

Compare the evidence with:

- [Input labels state meaning and mobile space](../../../../14%20Studio%20Production/Knowledge/Comparisons/Input%20labels%20state%20meaning%20and%20mobile%20space.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R079 Ability key hierarchy](R079%20Ability%20key%20hierarchy.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.
- [R096 Bloxburg mobile concept](R096%20Bloxburg%20mobile%20concept.md) — Compare input-to-action labeling, state semantics and spatial reflow across screen contexts.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
