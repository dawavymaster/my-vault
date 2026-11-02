---
title: "Purchase pending is not purchase failure"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Purchase pending is not purchase failure

Closing a purchase prompt does not prove a developer product was granted. Roblox directs creators to fulfill developer products through ProcessReceipt rather than treating the prompt-finished event as successful payment. The player-facing flow therefore needs a state between initiating a purchase and seeing confirmed ownership or currency. [Developer-product fulfillment](https://create.roblox.com/docs/production/monetization/developer-products).

For SMASH, specify pending, canceled, confirmed and unresolved states in plain language. A pending Credit purchase should not invite the player to buy again merely because a balance update is delayed. Keep a stable record of what product the interface is waiting for, while allowing the player to continue appropriate non-purchase activities.

Failure cases include granting currency optimistically and then granting it again from the receipt, showing “failed” after a local timeout even though fulfillment will arrive later, or displaying success before the profile save completes. These are distinct states with different recovery requirements.

Validate the proposed flow with delayed confirmation, repeated receipt delivery, disconnect and rejoin. Use fictional histories and a separate test environment for any later implementation checks. Ask whether the player can tell what is known and what remains pending. The design should make uncertainty honest without exposing internal identifiers or encouraging another payment as a troubleshooting step. Actual receipt correctness requires engineering verification beyond this research.

Research basis: [Roblox — Developer products](https://create.roblox.com/docs/production/monetization/developer-products) — repeatable purchases require receipt-based fulfillment; [Roblox — Data stores](https://create.roblox.com/docs/cloud-services/data-stores) — persistent inventory data and failed network writes require explicit handling. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Reward grants independent of reveal animation](Reward%20grants%20independent%20of%20reveal%20animation.md), [Displayed prices and managed pricing](Displayed%20prices%20and%20managed%20pricing.md), [Owned content and catalog migrations](Owned%20content%20and%20catalog%20migrations.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Owned equipped and purchase states](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Owned%20equipped%20and%20purchase%20states.md) — Purchase state must communicate uncertainty without granting or removing ownership optimistically.
<!-- /development:bridge -->
