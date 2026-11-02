---
title: ReceiptDecision — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ReceiptDecision.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReceiptDecision.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReceiptDecision

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReceiptDecision.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`ReceiptDecision` works with [MarketplaceService](../classes/MarketplaceService.md) to indicate the
acknowledgement of receipts.


`ReceiptDecision` is the required return type for callbacks registered with
[MarketplaceService:BindReceiptHandler()](../classes/MarketplaceService.md). The value you return
determines whether the receipt is marked as complete or remains unresolved for
future processing.


## Items

### NotProcessedYet

The receipt has not been processed yet. Returning this value keeps the
receipt unresolved so it will be redelivered to the user's handler later,
either during their existing session or the next time they join a server
if they have disconnected.


**Value:** 0

### Processed

The receipt has been processed and all benefits have been granted. The
receipt is marked as complete and will not be delivered again.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
