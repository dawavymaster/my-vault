---
title: MarketplaceService:BindReceiptHandler — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:BindReceiptHandler
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 2d929ed8298a97beed722048a911939a659df8d33fa1c05b25471aafff958a40
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:BindReceiptHandler — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:BindReceiptHandler(transactionType: ReceiptType, handler: Function, filter: Array?) -> RBXScriptConnection
```

Registers a callback to process receipts of a specific type.

`BindReceiptHandler` registers a callback to process receipts of a
specific [ReceiptType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md). You can use it to handle developer product
receipts ([ReceiptType.DeveloperProduct](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md)) and Robux transfer receipts
([ReceiptType.RobuxTransferSender](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md) and
[ReceiptType.RobuxTransferReceiver](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md)).

For [ReceiptType.DeveloperProduct](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md), you can register handlers in two
ways:

- **Filtered** &mdash; Pass a `filter` array of developer product IDs so
  the handler only fires for receipts whose `ProductId` is in that array.
  Use this to route specific products to dedicated handlers.
- **Catch-all** &mdash; Omit `filter` so the handler fires for any
  developer product receipt not already claimed by a filtered handler.

For developer products, `BindReceiptHandler` is an alternative to the
legacy [ProcessReceipt](ProcessReceipt%20-%20callback.md) callback.
A bound handler takes precedence; if no bound handler matches a developer
product receipt, it falls through to `ProcessReceipt`. This lets you adopt
`BindReceiptHandler` incrementally without removing an existing
`ProcessReceipt` callback.

The `handler` callback receives a receipt info dictionary and must return
an [ReceiptDecision](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptDecision.md) value:

- [ReceiptDecision.Processed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptDecision.md) &mdash; Indicates the receipt was
  successfully processed and all benefits have been granted. The receipt
  is marked as complete.
- [ReceiptDecision.NotProcessedYet](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptDecision.md) &mdash; Indicates the receipt has
  not been processed yet. The receipt remains unresolved and will be
  delivered again on the next opportunity.

#### Receipt Info Dictionary

The receipt info dictionary passed to the `handler` contains the following
fields:

<table size="small">
<thead>
  <tr>
    <th>Key</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
<tr>
  <td><code>PurchaseId</code></td>
  <td>string</td>
  <td>A unique identifier for this specific receipt.</td>
</tr>
<tr>
  <td><code>PlayerId</code></td>
  <td>number</td>
  <td>The <code>Class.Player.UserId</code> of the user associated with
  this receipt.</td>
</tr>
<tr>
  <td><code>PlaceIdWherePurchased</code></td>
  <td>number</td>
  <td>The place ID where the transaction was initiated.</td>
</tr>
<tr>
  <td><code>ReceiptType</code></td>
  <td><code>Enum.ReceiptType</code></td>
  <td>The type of this receipt.</td>
</tr>
<tr>
  <td><code>ProductId</code></td>
  <td>number</td>
  <td>The developer product ID. Only present for
  <code>Enum.ReceiptType.DeveloperProduct</code> receipts.</td>
</tr>
<tr>
  <td><code>CurrencyType</code></td>
  <td><code>Enum.CurrencyType</code></td>
  <td>The currency used for the purchase. Only present for
  <code>Enum.ReceiptType.DeveloperProduct</code> receipts.</td>
</tr>
<tr>
  <td><code>CurrencySpent</code></td>
  <td>number</td>
  <td>The amount of Robux involved in the transaction. For
  <code>Enum.ReceiptType.DeveloperProduct</code> receipts, this is the
  product's price. For
  <code>Enum.ReceiptType.RobuxTransferSender</code> receipts, this is
  the amount sent. For
  <code>Enum.ReceiptType.RobuxTransferReceiver</code> receipts, this is
  the amount received.</td>
</tr>
<tr>
  <td><code>TransferRequestId</code></td>
  <td>string</td>
  <td>The transfer request ID from
  <code>Class.MarketplaceService:PromptRobuxTransferAsync()</code>. Only
  present for <code>Enum.ReceiptType.RobuxTransferSender</code> and
  <code>Enum.ReceiptType.RobuxTransferReceiver</code> receipts.</td>
</tr>
</tbody>
</table>

#### Receipt Timing

For Robux transfer receipts, `handler` is invoked once the transfer
settles. A settled receipt is delivered to whichever server the user is
currently in (the user does not need to rejoin).

- [ReceiptType.RobuxTransferReceiver](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md) &mdash; Delivered to the server
  the receiver is currently in once the transfer settles. If the receiver
  is offline at that time, delivery happens the next time they join a
  server.
- [ReceiptType.RobuxTransferSender](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md) &mdash; Delivered immediately if
  the transfer settles synchronously. If the transfer is gated on receiver
  approval (for example, parental consent), delivery happens once the
  receiver accepts, to whichever server the sender is currently in or on
  their next join if they are offline.

For developer product receipts, `handler` is invoked when the purchase
completes while the buyer is on a server. If the handler returns
[ReceiptDecision.NotProcessedYet](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptDecision.md), or the buyer is not reachable, the
receipt remains unresolved and is redelivered on a later opportunity or
the next time the buyer joins a server.

The user must be on a server for `handler` to fire.

#### Errors

This method throws an error if:

- A handler is already registered for the same [ReceiptType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md) and
  product ID combination.
- A catch-all handler is already registered for the same
  [ReceiptType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md).

### Parameters

**transactionType** — `ReceiptType` — [ReceiptType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [ReceiptType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md) indicating which kind of receipt to handle.

**handler** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A callback function that receives a receipt info dictionary and must
return an [ReceiptDecision](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptDecision.md) value.

**filter** — `Array?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional array of product IDs. When provided, the handler only
fires for receipts matching those product IDs. Not supported for
`RobuxTransferSender` or `RobuxTransferReceiver` receipt types.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) that can be disconnected to
unregister the handler.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Monetization"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "MarketplaceService-BindReceiptHandler1",
  "MarketplaceService-BindReceiptHandler2"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#BindReceiptHandler) · [Exact member record](../../../Records/Members/274afd6cba769cc291ab.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
