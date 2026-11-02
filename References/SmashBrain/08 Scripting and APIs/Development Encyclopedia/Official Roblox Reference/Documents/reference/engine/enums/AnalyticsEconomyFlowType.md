---
title: AnalyticsEconomyFlowType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsEconomyFlowType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyFlowType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsEconomyFlowType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsEconomyFlowType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the direction of currency flow in an economy event logged by
[AnalyticsService:LogEconomyEvent()](../classes/AnalyticsService.md).


Passed as the `flowType` argument to
[AnalyticsService:LogEconomyEvent()](../classes/AnalyticsService.md) to indicate whether an
in-experience currency transaction is adding currency to or removing currency
from a player's balance. Use [Source](AnalyticsEconomyFlowType.md)
when the player gains currency (for example, purchasing coins with Robux or
earning gold from gameplay) and [Sink](AnalyticsEconomyFlowType.md) when
the player spends currency (for example, buying an item from a shop).


## Items

### Sink

Currency is being removed from the player's account.


**Value:** 0

### Source

Currency is being added to the player's account.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
