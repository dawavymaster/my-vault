---
title: "Hero cards that separate lore and gameplay"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Hero cards that separate lore and gameplay

A hero card must help a player choose without confusing story identity, rarity, ownership and combat behavior. A familiar superhero name can create expectations that the actual moveset does not satisfy. Present gameplay information as verified behavior for the current game version rather than as a general claim about the character.

SMASH's approved cards use real Roblox hero renders, rarity backgrounds, readable names and heart/fist numbers, without stars. A proposed content audit should identify what those numbers mean and ensure the same definitions appear in the combat HUD. Preserve varied poses and frame the body, especially when a large weapon would otherwise dominate the preview.

Failure cases include a health value from an old build, a rarity label interpreted as guaranteed combat strength, or an attractive render hiding the silhouette players will actually face. A locked card can also look selected even though it cannot be used in the next round.

Validate cards with current data inspection and a versioned screenshot comparison in a later implementation task. Ask unfamiliar players what they expect from each visible field. Test long names, ownership changes and alternate costumes. If a field cannot be defined consistently, resolve its meaning before inventing a more decorative presentation. The card should support a meaningful choice while staying faithful to the existing approved design.

Research basis: [Roblox — Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations) — item purpose and shop context should be understandable; [Figma — Explore component properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties) — component properties expose controlled text, visibility and instance choices. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Character identity and version boundaries](../../../14%20Studio%20Production/Knowledge/Concepts/Character%20identity%20and%20version%20boundaries.md) — separates character recognition from verified in-game capability.

Related: [UI and accessibility index](INDEX.md), [Color meaning with redundant labels](Color%20meaning%20with%20redundant%20labels.md), [Owned equipped and purchase states](Owned%20equipped%20and%20purchase%20states.md), [Handoff records for exact visual values](Handoff%20records%20for%20exact%20visual%20values.md)
