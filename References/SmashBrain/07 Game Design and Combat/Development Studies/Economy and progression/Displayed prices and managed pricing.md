---
title: "Displayed prices and managed pricing"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Displayed prices and managed pricing

A displayed price must match the price offered to that player at the point of purchase. Roblox's managed-pricing documentation combines regional pricing and optimization and flags hard-coded prices as a problem. Historical SMASH price notes are therefore useful context, not a safe source for permanent Robux labels. [Managed pricing](https://create.roblox.com/docs/production/monetization/managed-pricing).

A proposed shop audit should separate in-game Credit prices from platform purchase prices and identify each authoritative source. Loading a product's title without its current price should not create a believable but guessed offer. If a price cannot be verified, present an unavailable or loading state rather than copying an old amount.

Failure cases include a discount badge calculated from an outdated base price, a bundle's value comparison mixing different price contexts, or a cached label remaining after an offer changes. A player can reasonably distrust the entire shop after one mismatch even if the final platform prompt is correct.

Validate a set of hypothetical price responses, including changes, missing data and different supported user contexts. Compare shop label, confirmation wording and final offered amount. Review rounding and currency symbols separately from item quantities. Do not change managed-pricing enrollment during research; any implementation proposal should explain how current data reaches the UI and how stale values stop being actionable.

Research basis: [Roblox — Managed pricing](https://create.roblox.com/docs/production/monetization/managed-pricing) — regional and optimized prices make hard-coded display prices unsafe. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Purchase pending is not purchase failure](Purchase%20pending%20is%20not%20purchase%20failure.md), [Bundle value and truthful comparisons](Bundle%20value%20and%20truthful%20comparisons.md), [Daily shop rollover without false urgency](Daily%20shop%20rollover%20without%20false%20urgency.md)
