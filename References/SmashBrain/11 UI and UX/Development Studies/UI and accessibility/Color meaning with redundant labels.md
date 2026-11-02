---
title: "Color meaning with redundant labels"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Color meaning with redundant labels

SMASH uses rarity colors and ability-type colors for different purposes. A player should not need perfect color discrimination or prior memorization to tell them apart. Preserve the approved palette, then support it with meaningful text, placement and symbols already consistent with the visual system.

For a proposed review, list every color-dependent decision: selecting a rarity, identifying an action type, reading available versus unavailable, and recognizing damage or progress. Rarity labels should say Common, Uncommon, Rare, Legendary, Mythical or Special where relevant. An ability's type cue should not imply that its border color is the hero's rarity.

Failure cases include a green control meaning both purchase and already owned, or a red marker meaning both danger and a desirable rarity. Adding more colors can increase ambiguity when the underlying meaning remains undefined. A legend on another page may not help during a fast combat decision.

Validate in grayscale and with color-vision simulation as diagnostic aids, then ask people to identify states without the legend. Check whether the same symbol has conflicting meanings in another screen. Keep combat additions restrained so redundant meaning does not become redundant clutter. The goal is enough independent evidence to make the correct decision, while retaining the owner-approved art direction and hero-specific identity.

Research basis: [Roblox — Accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility) — non-color cues and player accessibility preferences matter; [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Theme089 states before new visual surfaces](Theme089%20states%20before%20new%20visual%20surfaces.md), [Contrast over metal and moving worlds](Contrast%20over%20metal%20and%20moving%20worlds.md), [Hero cards that separate lore and gameplay](Hero%20cards%20that%20separate%20lore%20and%20gameplay.md)
