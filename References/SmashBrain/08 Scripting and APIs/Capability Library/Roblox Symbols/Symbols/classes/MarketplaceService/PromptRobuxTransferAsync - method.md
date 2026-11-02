---
title: MarketplaceService:PromptRobuxTransferAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:PromptRobuxTransferAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: abfefb64d3704a3ebcbe8a38e5b4c4f534622c0e7b8bee9f49d96f63a86c7ebf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:PromptRobuxTransferAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:PromptRobuxTransferAsync(sender: Player, receiverUserId: int64, amount: int64) -> string
```

Initiates a Robux transfer from the sender to another user.

`PromptRobuxTransferAsync` initiates a Robux transfer from the `sender` to
the user specified by `receiverUserId`. This is a server-only method and
must be called from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with `RunContext` set to `Server`.

After a successful transfer, both the sender and receiver will have
receipts delivered to their respective
[BindReceiptHandler](BindReceiptHandler%20-%20method.md)
callbacks:

- The sender's receipt has [ReceiptType.RobuxTransferSender](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md).
- The receiver's receipt has [ReceiptType.RobuxTransferReceiver](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ReceiptType.md).

Both receipts include a `TransferRequestId` field matching the
`transferRequestId` returned by this method, which you can use for logging
or to correlate sender and receiver receipts.

#### Receipt Timing

Both receipts are delivered to whichever server the corresponding user is
currently in once the transfer settles (neither side needs to rejoin). If
a transfer is gated on receiver approval, for example parental consent for
the receiver's account, it does not settle until approval lands; receipts
are delivered after that point.

- **Receiver receipt** is delivered to the server the receiver is
  currently in once the transfer settles, or on their next session join if
  they are offline.
- **Sender receipt** is delivered immediately if the transfer settles
  synchronously. If approval is required, it is delivered to the server
  the sender is currently in once the receiver accepts, or on the sender's
  next session join if they are offline.

#### Errors

This method throws an error if:

- The `sender` is not a valid [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) instance.
- `receiverUserId` is not a positive integer.
- `amount` is not a positive integer.
- The method is called from the client instead of the server.

### Parameters

**sender** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) initiating the transfer. Must be a valid player
currently in the server.

**receiverUserId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [UserId](../Player/UserId%20-%20property.md) of the user who will receive the
Robux.

**amount** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The amount of Robux to transfer. Must be a positive integer.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A string `transferRequestId` that uniquely identifies this transfer
request. Use this ID to correlate with receipts delivered through
[BindReceiptHandler](BindReceiptHandler%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "PromptExternalPurchase"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "MarketplaceService-PromptRobuxTransferAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptRobuxTransferAsync) · [Exact member record](../../../Records/Members/a85c596baf951adbe9b4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
