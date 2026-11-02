---
title: "UI and accessibility development index"
tags: [development, product, index]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# UI and accessibility

Production questions for SMASH Universe. These are researched proposals, not evidence of current live behavior. Owner-approved locomotion, G-only stun/knockdown and Theme089/Inked Steel remain constraints. Source pages were read on 2026-10-15; older creator articles are version-scoped design explanations. Tests below are proposed investigations, not completed runs.

- [Theme089 states before new visual surfaces](Theme089%20states%20before%20new%20visual%20surfaces.md) — A polished screen can still fail because its states are undefined.
- [Responsive layout with an approved baseline](Responsive%20layout%20with%20an%20approved%20baseline.md) — Exact approved canvas values and responsive behavior are compatible only when their relationship is specified.
- [Safe areas and combat control reservations](Safe%20areas%20and%20combat%20control%20reservations.md) — The visible screen is not entirely available for custom controls.
- [Touch intent and simultaneous actions](Touch%20intent%20and%20simultaneous%20actions.md) — A touch interface must support combinations of actions, not merely show every keyboard command.
- [Gamepad focus across nested panels](Gamepad%20focus%20across%20nested%20panels.md) — Controller navigation is a visible path through decisions.
- [Input glyphs that follow actual context](Input%20glyphs%20that%20follow%20actual%20context.md) — A control hint is useful only if it describes the input the player can use now.
- [Preferred text size without hidden clipping](Preferred%20text%20size%20without%20hidden%20clipping.md) — Larger preferred text can expose layout assumptions that ordinary screenshots miss.
- [Contrast over metal and moving worlds](Contrast%20over%20metal%20and%20moving%20worlds.md) — A text label may be readable over a static mockup and disappear over a moving arena.
- [Color meaning with redundant labels](Color%20meaning%20with%20redundant%20labels.md) — SMASH uses rarity colors and ability-type colors for different purposes.
- [Reduced motion with equivalent information](Reduced%20motion%20with%20equivalent%20information.md) — Reducing motion should preserve the information an animation conveys.
- [Subtitle lanes and audio independence](Subtitle%20lanes%20and%20audio%20independence.md) — Audio contributes character and impact, but it should not be the only way to understand a consequential event.
- [Notification priority during combat](Notification%20priority%20during%20combat.md) — Every notification competes with the opponent for attention.
- [Loading and stale data as explicit states](Loading%20and%20stale%20data%20as%20explicit%20states.md) — An interface must distinguish loading, missing, unavailable and empty.
- [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md) — A shop card should reveal whether its action spends currency, changes equipment or merely opens details.
- [Hero cards that separate lore and gameplay](Hero%20cards%20that%20separate%20lore%20and%20gameplay.md) — A hero card must help a player choose without confusing story identity, rarity, ownership and combat behavior.
- [Health trails and truthful damage reading](Health%20trails%20and%20truthful%20damage%20reading.md) — The red trailing health segment communicates recent loss, while the main fill communicates current health.
- [Localization expansion in fixed chrome](Localization%20expansion%20in%20fixed%20chrome.md) — Localization changes the amount and structure of text, not just its language.
- [Handoff records for exact visual values](Handoff%20records%20for%20exact%20visual%20values.md) — A handoff should make an approved design reproducible without asking an implementer to infer hidden values from a screenshot.

Related: [Development home](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Knowledge home](../../../14%20Studio%20Production/Knowledge/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

Project context: [Approved Inked Steel direction](../../SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md), [UI reference index](../../SMASH%20UI/INDEX.md). Historical notes locate decisions and systems; they are not current-code verification.

<!-- development:specialist -->
## Specialist and cross-discipline work

[UI and Accessibility Specialist](../../../14%20Studio%20Production/Agents/UI%20and%20Accessibility%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
