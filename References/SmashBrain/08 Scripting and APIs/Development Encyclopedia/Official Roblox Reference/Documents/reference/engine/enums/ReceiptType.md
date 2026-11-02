---
title: ReceiptType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ReceiptType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReceiptType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReceiptType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ReceiptType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`ReceiptType` is used to work with server-sided receipt processing.


`ReceiptType` works with [MarketplaceService:BindReceiptHandler()](../classes/MarketplaceService.md) to
indicate the different type of receipts a developer can bind to for
processing. When you call
[BindReceiptHandler](../classes/MarketplaceService.md), you pass a
`ReceiptType` to specify which kind of receipt your handler should process.

`DeveloperProduct` is used for developer product purchases and provides a
`BindReceiptHandler`-based alternative to the legacy
[ProcessReceipt](../classes/MarketplaceService.md) callback.
`RobuxTransferSender` and `RobuxTransferReceiver` are used for Robux
transfers, described below.

For Robux transfers initiated with
[PromptRobuxTransferAsync](../classes/MarketplaceService.md),
two receipts are generated: one for the sender (`RobuxTransferSender`) and one
for the receiver (`RobuxTransferReceiver`). You should register handlers for
both types to fully process a transfer.

Transfer receipts are delivered to whichever server the user is currently in
once the transfer settles (the user does not need to rejoin). If the user is
offline when the transfer settles, the receipt is delivered the next time they
join a server. See
[BindReceiptHandler](../classes/MarketplaceService.md) for
details.


## Items

### DeveloperProduct

Used for processing receipts from developer product purchases made with
[PromptProductPurchase](../classes/MarketplaceService.md).
The receipt includes `ProductId`, `CurrencyType`, and `CurrencySpent`
fields. A handler bound for this type processes developer product receipts
in place of the legacy
[ProcessReceipt](../classes/MarketplaceService.md) callback;
receipts with no matching bound handler fall through to `ProcessReceipt`.


**Value:** 0

### RobuxTransferSender

Used for processing receipts for the user who initiated a Robux transfer.
The receipt's `PlayerId` is the sender's user ID and includes a
`TransferRequestId` field. Delivered immediately if the transfer settles
synchronously. If receiver approval is required, delivered to the server
the sender is currently in once the receiver accepts, or on the sender's
next session join if they are offline.


**Value:** 1

### RobuxTransferReceiver

Used for processing receipts for the user who received Robux via a
transfer. The receipt's `PlayerId` is the receiver's user ID and includes
a `TransferRequestId` field. Delivered to the server the receiver is
currently in once the transfer settles, or on their next session join if
they are offline.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
