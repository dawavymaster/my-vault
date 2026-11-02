---
title: PurchaseOption — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PurchaseOption.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PurchaseOption.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PurchaseOption

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PurchaseOption.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the type of purchase option in a bulk purchase prompt.


The [PurchaseOption](PurchaseOption.md) enum specifies the type of purchase option when
building the `PurchaseOptions` array for
[MarketplaceService:PromptBulkPurchase()](../classes/MarketplaceService.md).

Use `TimedOption` for timed option durations and `Permanent` for standard
full-price purchase. Only one entry is allowed in `PurchaseOptions`; providing
more than one throws an error.

Do not hardcode duration values when using `TimedOption`. Always retrieve
available durations from the backend APIs and pass them through, as they may
change at any time.


## Items

### TimedOption

A timed ownership option. The `Value` field specifies the duration in
seconds.


**Value:** 1

### Permanent

A permanent ownership purchase option.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
