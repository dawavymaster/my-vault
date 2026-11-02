---
title: AnalyticsEconomyTransactionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsEconomyTransactionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyTransactionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsEconomyTransactionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyTransactionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Categorizes the context of an in-experience economic transaction for use with
[AnalyticsService:LogEconomyEvent()](../classes/AnalyticsService.md).


This enum provides recommended values for the `transactionType` parameter of
[AnalyticsService:LogEconomyEvent()](../classes/AnalyticsService.md). Because `transactionType` is typed
as a string, pass the `Name` property of the enum item (for example,
[AnalyticsEconomyTransactionType.IAP.Name](https://create.roblox.com/docs/reference/engine/enums/AnalyticsEconomyTransactionType.md%29). Using these standard values
enables Roblox-provided analytics charts to break down economy data by
transaction context. Custom strings are also accepted; the experience is
limited to 20 unique transaction types total.


## Items

### IAP

Represents a source of currency purchased via Robux, for example
in-experience "gold" purchased for Robux.


**Value:** 0

### Shop

Purchases within a shop, for example in-experience "coins" used to buy an
item within the experience.


**Value:** 1

### Gameplay

Currency earned or paid through gameplay, for example in-experience "gold"
earned from winning a match.


**Value:** 2

### ContextualPurchase

Purchase with direct context to a reward, for example in-experience "gold"
used to purchase an extra life.


**Value:** 3

### TimedReward

Time-based reward, for example in-experience "gold" rewarded for logging
in daily.


**Value:** 4

### Onboarding

Transaction related to onboarding, for example in-experience "gold"
rewarded for completing the tutorial.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
