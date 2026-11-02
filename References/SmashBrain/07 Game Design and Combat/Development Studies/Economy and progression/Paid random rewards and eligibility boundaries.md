---
title: "Paid random rewards and eligibility boundaries"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Paid random rewards and eligibility boundaries

A reward bought with Credits may still be a paid random item. Roblox's current guidance includes random rewards bought with currency purchasable with Robux and requires respecting per-user restrictions. The historical SMASH shop notes describe both Robux Credit packs and random Character Packs, so that relationship needs a current implementation audit. [Official paid-random-item guidance](https://create.roblox.com/docs/production/monetization/paid-random-items).

The proposed audit should map every path into the generator: shop button, saved pack, quest award and any direct request. Distinguish truly unpaid rewards from paid-currency paths. Do not assume that a player earning some Credits makes a shared paid-currency generator exempt. Keep eligibility unavailable while a failed policy lookup is unresolved; that is a conservative product proposal, not a quoted platform fallback rule.

Failure cases include hiding one button while another path still opens the same paid generator, treating a policy error as permission, or displaying a technical restriction as an accusation against the player. A blocked purchase should leave ordinary gameplay and already-owned content understandable.

Validate a paper eligibility matrix, then require a separately authorized code review of every entry point. Include eligible, restricted and lookup-failed cases, plus reconnection while a panel is open. Record the exact policy page and review date. This note identifies a verification obligation; it does not assert that the current live game is compliant or noncompliant.

Research basis: [Roblox — Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items) — paid random outcomes, actual odds and per-user restrictions; [Roblox — PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService) — policy lookup distinguishes an error from restricted eligibility. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md) — historical purchase-path evidence requiring current-code comparison.

Related: [Economy and progression index](INDEX.md), [Individual reward odds and actual outcomes](Individual%20reward%20odds%20and%20actual%20outcomes.md), [Guaranteed progression alongside collections](Guaranteed%20progression%20alongside%20collections.md), [Purchase pending is not purchase failure](Purchase%20pending%20is%20not%20purchase%20failure.md)
