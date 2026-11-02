---
title: "Owned equipped and purchase states"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Owned equipped and purchase states

A shop card should reveal whether its action spends currency, changes equipment or merely opens details. Owned and equipped are not interchangeable. A player can own a skin without using it, and can inspect an unavailable item without being able to purchase it. The state model should be clear before animation or merchandising polish.

For SMASH, preserve the documented steel treatment for owned/equipped and the approved purchasing controls, then verify current behavior before designing updates. Include pending, canceled, unavailable and confirmed fulfillment states. Roblox distinguishes receipt-based developer-product fulfillment from the purchase prompt closing; the interface must not celebrate an unconfirmed grant.

Failure cases include a gold EQUIP button being mistaken for another charge, a canceled prompt displaying success, or a late receipt causing a second purchase invitation after the item was already granted. Reusing one optimistic label across all product types hides meaningful differences.

Validate the complete path for an owned skin, a purchasable skin, a locked hero, a credit product and a restricted random reward. Ask participants to predict whether each button will spend, equip or inspect before using it. Include interruption and delayed fulfillment. The result should be a reviewable state table and matching Figma component requirements, with actual payment processing left to a separately authorized technical review.

Research basis: [Roblox — Developer products](https://create.roblox.com/docs/production/monetization/developer-products) — repeatable purchases require receipt-based fulfillment; [Figma — Create and use variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants) — variants organize different component states. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Interface state before motion polish](../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md) — specializes state meaning for commerce and equipment.

Related: [UI and accessibility index](INDEX.md), [Theme089 states before new visual surfaces](Theme089%20states%20before%20new%20visual%20surfaces.md), [Loading and stale data as explicit states](Loading%20and%20stale%20data%20as%20explicit%20states.md), [Gamepad focus across nested panels](Gamepad%20focus%20across%20nested%20panels.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Purchase pending is not purchase failure](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Economy%20and%20progression/Purchase%20pending%20is%20not%20purchase%20failure.md) — Purchase state must communicate uncertainty without granting or removing ownership optimistically.
<!-- /development:bridge -->
