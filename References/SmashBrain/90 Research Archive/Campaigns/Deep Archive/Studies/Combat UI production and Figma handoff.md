---
title: "Combat UI production and Figma handoff"
tags: [research, deep-archive, ui, figma, battlegrounds, inked-steel]
date: 2026-10-14
status: research-proposal
implementation: false
---
# Combat UI production and Figma handoff

## Scope and approved visual baseline

This is a proposed production exercise for combat UI, not a redesign or an implementation report. The [approved Inked Steel direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) preserves Theme089 window art, gold PanelArt, bevel buttons, badges, and established shapes. It adds machined metal surfaces, restrained ink, and limited comic accents. The [owner preferences](../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) also require exact approved canvas values, soft shadows, and the correct text-size policy for redesigned screens. These local decisions take precedence over the neutral sample interfaces in the tutorials.

Four [official Figma videos](../Records/ui_finish_media_candidates.json) were verified through public metadata: the 2024 Learning Auto Layout workshop, Luis Ouriach and Jacob Miller's Config 2023 variables session, the 2022 Component Properties tutorial, and Lauren Byrne's 2024 Auto Layout guide. Together they run 2 hours 31 minutes 41 seconds. Titles, dates, descriptions, chapters, and the official channel were checked; their footage and captions were not reviewed in this lane. The following original exercise connects their stated topics to SMASH, using current documentation to check feature claims.

## Define the combat question before building the component

A combat ability card should answer whether the action is available, what input invokes it, and why it cannot currently execute. Those are different questions. A cooldown timer explains time; a disabled state might instead reflect an active cinematic, an unavailable target, or another rule. A single gray overlay cannot reliably explain all of them. Propose a small state table before drawing anything, with an accepted game-state source for every displayed message.

Keep decorative identity separate from those meanings. Theme089 chrome can remain visually stable while the inner content changes. Gold should continue to indicate the approved hierarchy rather than becoming the universal color for every positive state. The hero's ability-type color should come from the actual project mapping, not a tutorial palette or a placeholder in a mockup. A ready ability should remain recognizable without relying only on hue or a continuously pulsing border.

## Reusable properties should express meaningful differences

Figma's current [component-property documentation](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties) describes text, boolean, instance-swap, variant, and slot properties. It also records the deprecation of simplified instances beginning March 23, 2026, so the older video should not be followed as an exact current-interface walkthrough. Use the stable idea of exposing intentional changes while checking the current editor for their controls.

For an ability card, propose editable properties for the icon, display name, input glyph, optional resource label, and visual interaction state. Keep the actual cooldown calculation outside the design component. A mock timer can illustrate formatting, but it is not evidence that server time or prediction is implemented. Document which combinations are valid: a ready card may be focused, a cooling card may still be selected for explanation, and a hidden action should not reserve an unexplained empty slot.

Avoid multiplying a complete card for every character, input device, cooldown value, and focus condition. Separate stable appearance from content and behavior. At the same time, do not force fundamentally different structures into one oversized component with dozens of unrelated toggles. A charge-based resource and a simple cooldown may share a frame while needing distinct inner arrangements. The component contract should make that distinction explicit.

## Layout must preserve the approved chrome

The [official auto-layout guide](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma) describes frames that adjust to content through layout rules such as direction, spacing, padding, and alignment. In this exercise, use those rules for labels, repeated cards, and groups. Do not assume the existence of an auto-layout frame automatically produces an appropriate mobile combat HUD.

Propose a three-part construction: a stable decorative shell, a content layout inside its usable area, and a separate interaction region. The shell protects the approved cut corners and bevels; the content handles longer names and changing numbers; the interaction region follows the intended control behavior. Decorative overhang should not push a neighboring ability away whenever a glow appears. Likewise, a focus border should not resize the entire row.

Build a narrow-screen state by changing arrangement and priority, not by shrinking every approved value indiscriminately. Preserve the established distinction between exact canvas typography on redesigned Inked Steel screens and the older readability policy on screens awaiting redesign. If the approved composition cannot fit a supported viewport, record the specific conflict for a design decision. Do not silently invent new font sizes and later claim an exact match.

## Variables should record purpose rather than random colors

The current [Figma variables guide](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma) provides the reference for reusable values and modes; the Config session is a historical introduction to that workflow. Propose semantic names such as primary text, inactive surface, danger confirmation, and focus emphasis, mapped to existing approved values. A variable should explain the role of a value, not merely give another name to an arbitrary yellow.

Keep rarity, ability type, and interaction state as separate concepts. A legendary hero can have an unavailable ability; a red ability-type edge does not necessarily mean damage was received. If one variable controls all three because their initial colors happen to match, a later change will create unrelated visual regressions. Document those distinctions in the handoff and choose sample data that exposes them rather than testing only one convenient hero.

## Export the surface, retain editable information

The approved direction calls for Figma-authored panel art and real Roblox hero renders. Preserve that scope: Figma can author graphic surfaces and component specifications, while Blender or the existing render pipeline supplies appropriate character imagery. A UI exercise does not justify downloading unrelated models or material packs. No such assets were acquired for this study.

Roblox's [9-slice documentation](https://create.roblox.com/docs/ui/9-slice) explains how corners and edges scale differently to preserve a border across sizes. For a Theme089 panel, propose an export record containing source dimensions, protected corner regions, intended minimum size, transparency, and slice settings. Check the stretched result rather than assuming every illustrated bevel tolerates every aspect ratio. Keep changing labels, numbers, and localized text editable instead of baking them into the image.

## Handoff must include behavior and stress cases

A handoff packet should show the approved canvas reference, component names, exact visual values, exported image references, and the state table. Add an input map for keyboard, controller, and touch, plus the intended focus order where selection navigation applies. A beautiful hover state is irrelevant to a touch user unless an equivalent pressed or selected response is specified. These are proposed deliverables, not existing implementation claims.

Include stress states: the longest real ability name, missing icon, large cooldown value, interrupted action, active subtitle, low health, and several nearby effects. Check that the player's own subtitle region does not conflict with ability controls and that the HUD remains above the intended safe area. Preserve the owner's rejection of the M MENU button and the obsolete top match banner; tutorials are not authority to restore them.

## A focused acceptance exercise

After separate implementation authorization, compare one hero's HUD against its approved canvas at the same reference size. Then test actual movement and fighting on each supported input method. Ask whether the player can identify an available action while aiming, distinguish a confirmed hit from a block, and recover orientation after a cinematic. Inspect both the normal appearance and reduced-motion settings if supported. Record the result rather than declaring success from a static export.

Use the longer workshop for one guided component build and the shorter guide for targeted troubleshooting. The variables session and component-properties tutorial should then help consolidate that component rather than trigger a full design-system rewrite. A useful outcome is one well-specified ability card and its behavior across several states. No Figma file, Roblox interface, or gameplay test was created by this research pass.

## Related

[Battlegrounds curriculum](Battlegrounds%20combat%20curriculum%20INDEX.md) · [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [UI video queue](../Records/ui_finish_media_candidates.json)
