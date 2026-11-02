---
title: "Product type follows the promised entitlement"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Product type follows the promised entitlement

Choose the product mechanism after defining the entitlement. A permanent privilege, repeatable currency purchase and time-limited progression program are different promises. Roblox documents passes as one-time purchases and developer products as repeatable purchases; the similarly named season pass is a design system with its own progress and reward rules.

For SMASH, write a catalog contract containing what is granted, how often it can be bought, whether it expires, how it is equipped and what happens if it is already owned. A skin, hero unlock and Credit bundle should not share an implementation merely because they appear in the same shop grid.

Failure cases include a permanent item being sold repeatedly without explaining duplicates, a temporary benefit looking permanent, or a season reward being confused with a general experience pass. Catalog names that conceal duration make later support and migration much harder.

Validate every proposed offer against a fictional account that already owns part or all of it. Walk through purchase, rejoin, expiration if applicable, and item removal from the visible shop. Ensure the interface distinguishes availability for sale from continued ownership. The resulting entitlement table should guide future engineering and Figma work; this research neither creates products nor changes external pricing or account settings.

Research basis: [Roblox — Passes](https://create.roblox.com/docs/production/monetization/passes) — passes provide one-time-purchase privileges; [Roblox — Developer products](https://create.roblox.com/docs/production/monetization/developer-products) — repeatable purchases require receipt-based fulfillment; [Roblox — Season pass design](https://create.roblox.com/docs/production/game-design/season-pass-design) — season parameters and mission effort need explicit design. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Owned content and catalog migrations](Owned%20content%20and%20catalog%20migrations.md), [Bundle value and truthful comparisons](Bundle%20value%20and%20truthful%20comparisons.md), [Collection completion and long-term ownership](Collection%20completion%20and%20long-term%20ownership.md)
