---
title: MarketplaceService:PromptBulkPurchase — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:PromptBulkPurchase
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 7f96c2377b64cbf6b2c4cf61398f4c8f6e565499637043a7337ae9afef7e5726
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:PromptBulkPurchase — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:PromptBulkPurchase(player: Player, lineItems: Array, options: Dictionary) -> ()
```

Prompts a user to purchase multiple avatar items with the given `assetId`
or `bundleId`.

Prompts a user to purchase multiple avatar items with the given `assetId`
or `bundleId`. Does not work with non-avatar items.

`PromptBulkPurchase` only allows prompting from server scripts.

For limited items, original copies are prompted until they run out,
regardless of the price. Once original copies are out, resale copies are
prompted.

A maximum of 20 items can be added to a single bulk purchase prompt.

#### PurchaseOptions

Each line item can optionally include a `PurchaseOptions` array to control
which purchase option appears in the prompt. If omitted, the user is
prompted for a permanent purchase only (default behavior).

`PurchaseOptions` currently supports only one entry. If more than one
option is provided, the API throws an error.

Each entry in `PurchaseOptions` contains:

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
    <td><code>Type</code></td>
    <td>Enum</td>
    <td><code>Enum.PurchaseOption.TimedOption</code> for a timed option, or <code>Enum.PurchaseOption.Permanent</code> for standard purchase.</td>
  </tr>
  <tr>
    <td><code>Value</code></td>
    <td>number</td>
    <td>Required for <code>TimedOption</code>. The duration in seconds.</td>
  </tr>
  </tbody>
</table>

**Do not hardcode duration values.** Available durations and prices are
determined by the backend and may change at any time. Always retrieve them
from one of the following APIs and pass the values through to
`PurchaseOptions`:

- [MarketplaceService:GetProductInfoAsync()](GetProductInfoAsync%20-%20method.md)
- [AvatarEditorService:GetItemDetailsAsync()](../AvatarEditorService/GetItemDetailsAsync%20-%20method.md)
- [AvatarEditorService:GetBatchItemDetailsAsync()](../AvatarEditorService/GetBatchItemDetailsAsync%20-%20method.md)
- [AvatarEditorService:SearchCatalogAsync()](../AvatarEditorService/SearchCatalogAsync%20-%20method.md)

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user to prompt to purchase items.

**lineItems** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of avatar items to be included in the bulk purchase.

Each line item contains the following structure:

```lua
{
  Type: MarketplaceProductType,
  Id: string,
  PurchaseOptions: { {Type: PurchaseOption, Value: number?} }?
}
```

Each line item contains the following pairs:

- `Type`: The corresponding [MarketplaceProductType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MarketplaceProductType.md) (Enum).
- `Id`: The ID of the asset or bundle.
- `PurchaseOptions`: Optional. An array containing a single purchase
  option to display in the prompt. If omitted, the permanent purchase
  is prompted. See the PurchaseOptions section below for details.

**options** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Not available at this time.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "Prompt-Bulk-Purchase-Local",
  "Prompt-Bulk-Purchase-Server",
  "MarketplaceService-PromptBulkPurchase-TimedOptions"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptBulkPurchase) · [Exact member record](../../../Records/Members/b8a6d8f297712952aee8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
