---
title: "Owned content and catalog migrations"
tags: [development, product, economy-and-progression ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Owned content and catalog migrations

Removing an item from sale and removing it from a player's inventory are different operations. Catalog changes need a product policy for old identifiers, renamed skins, retired previews and revised release availability. Without that policy, a routine content update can look like lost purchases or erased progress.

For SMASH, build a proposed entitlement map that links stable item identity to current display data. Historical names and asset references should remain traceable even when the visible title changes. Separate staff access from ordinary ownership so a test account does not conceal a migration problem.

Failure cases include a renamed hero becoming locked again, an equipped retired skin pointing to a missing preview, or a duplicate compensation rule treating a migrated item as new. A blanket default inventory can appear to fix a loading failure while actually overwriting a returning player's collection.

Validate with fictional profiles from several schema versions, including partial collections and an equipped item no longer sold. Define what the user sees while migration or loading is uncertain. Require a future engineering review of persistence and recovery before changing live data. The product outcome should be a clear statement of retained ownership and any deliberate exception, with an understandable explanation for the player rather than a silent disappearance.

Research basis: [Roblox — Data stores](https://create.roblox.com/docs/cloud-services/data-stores) — persistent inventory data and failed network writes require explicit handling; [Roblox — Passes](https://create.roblox.com/docs/production/monetization/passes) — passes provide one-time-purchase privileges. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Economy and progression index](INDEX.md), [Collection completion and long-term ownership](Collection%20completion%20and%20long-term%20ownership.md), [Reward grants independent of reveal animation](Reward%20grants%20independent%20of%20reveal%20animation.md), [Daily shop rollover without false urgency](Daily%20shop%20rollover%20without%20false%20urgency.md)
