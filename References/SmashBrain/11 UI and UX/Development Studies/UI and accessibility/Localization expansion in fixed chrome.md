---
title: "Localization expansion in fixed chrome"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Localization expansion in fixed chrome

Localization changes the amount and structure of text, not just its language. A short English purchase label may expand, move its currency term or require a different word order. Build layout expectations around complete meaning so translations do not lose the condition that makes an action safe to understand.

For SMASH, identify strings that combine a hero name, action, amount and eligibility reason. Store these as meaningful messages for future localization work instead of assembling fragments that assume English order. Preserve approved chrome and baseline typography, then propose controlled growth or wrapping where needed. Proper names and control symbols need deliberate treatment.

Failure cases include a price clipped after its number, a negation hidden on a second line, or an ownership label shortened until it resembles a purchase invitation. Automatic translation can also change a move name whose established game meaning should remain consistent across screens.

Validate with real translations when available and expanded placeholder strings as an early stress test. Have a fluent reviewer check intent; layout survival alone does not establish translation quality. Include policy restrictions, pending transactions and tutorial instructions, not only titles. Record which strings are approved names and which should translate. Any current runtime support must be verified separately because a localized mockup does not prove the live game uses the same text source.

Research basis: [Roblox — Localization](https://create.roblox.com/docs/production/localization) — automatic and manual translation are supported workflows; [Roblox — Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers) — UI supports automatic sizing and size constraints. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [UI and accessibility index](INDEX.md), [Responsive layout with an approved baseline](Responsive%20layout%20with%20an%20approved%20baseline.md), [Preferred text size without hidden clipping](Preferred%20text%20size%20without%20hidden%20clipping.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md)
