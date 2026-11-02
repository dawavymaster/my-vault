---
title: CurrencyType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CurrencyType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CurrencyType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CurrencyType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CurrencyType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The CurrencyType Enum is used with [MarketplaceService](../classes/MarketplaceService.md) to set the
currency used.


The CurrencyType Enum is used with [MarketplaceService](../classes/MarketplaceService.md) to set the
currency used. As tickets no longer exist on the Roblox platform, this enum is
**ignored** in most API that previously used it, such as
[PromptPurchase](../classes/MarketplaceService.md).


**Deprecation Message:** Tickets have been removed, so this Enum shouldn't need to be used.


## Items

### Default

Use the default currency (Robux), equivalent to not specifying a currency.


**Value:** 0

### Robux

Use Robux.


**Value:** 1

### Tix

Use Tickets.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
